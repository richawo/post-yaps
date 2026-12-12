/**
 * Post to X (Twitter) with images, or as a thread, with the Post Yaps API, in TypeScript.
 *
 * Saves an X draft with up to 4 images and, with --schedule, schedules it. With --thread a
 * caption longer than 280 characters is split into up to 10 replies (images go on the
 * first part). Thread delivery is new: check the result on X the first time you use it.
 *
 *   npx tsx x-post.ts --caption "Dark mode is here." --image https://example.com/shot.png --schedule
 *   npx tsx x-post.ts --caption "$(cat thread.txt)" --thread --replies following
 *
 * Needs POST_YAPS_API_KEY (create one on the Agents page in Post Yaps) and a connected X
 * account. X settings: https://post.yaps.ai/docs/platforms/#x
 */
import { parseArgs } from "node:util";
import { PostYaps } from "post-yaps";

const { values } = parseArgs({
  options: {
    caption: { type: "string" },
    image: { type: "string", multiple: true, default: [] },
    thread: { type: "boolean", default: false },
    replies: { type: "string", default: "everyone" }, // everyone, following or mentionedUsers
    at: { type: "string" }, // ISO 8601, for example 2026-12-20T09:00:00Z
    schedule: { type: "boolean", default: false },
  },
});
if (!values.caption) throw new Error("Pass --caption.");

const postYaps = new PostYaps({ baseUrl: process.env.POST_YAPS_BASE_URL });
const { channels } = await postYaps.channels.list();
const x = channels.find((channel) => channel.provider === "x" && !channel.disabled);
if (!x) throw new Error("Connect an X account in Post Yaps first.");

const mediaIds: string[] = [];
for (const url of values.image) mediaIds.push((await postYaps.media.fromUrl({ url })).id);

const draft = await postYaps.posts.quick({
  caption: values.caption,
  channelIds: [x.id],
  mediaIds,
  scheduledAt: values.at ?? tomorrowAtNine(),
  overrides: [{ channelId: x.id, settings: { thread: values.thread, who_can_reply_post: values.replies } }],
});

console.log(`Draft saved: ${draft.post.id}`);
for (const issue of draft.issues) console.log(`To fix: ${issue.message}`);
if (values.schedule && draft.issues.length === 0) {
  // Scheduling publishes to the real account at the saved time.
  await postYaps.posts.schedule(draft.post.id, { revision: draft.post.revision });
  console.log(`Scheduled for ${draft.post.scheduledAt}.`);
} else if (!values.schedule) {
  console.log("Not scheduled. Run again with --schedule, or schedule it in the Post Yaps app.");
}

function tomorrowAtNine(): string {
  const now = new Date();
  return new Date(Date.UTC(now.getUTCFullYear(), now.getUTCMonth(), now.getUTCDate() + 1, 9)).toISOString();
}
