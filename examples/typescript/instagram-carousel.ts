/**
 * Post an Instagram carousel with the Post Yaps API, in TypeScript.
 *
 * Imports 2 to 10 images (or MP4 videos) from public HTTPS URLs in the order given, saves an
 * Instagram feed post and, with --schedule, schedules it. Works with Instagram professional
 * accounts connected to Post Yaps.
 *
 *   npx tsx instagram-carousel.ts https://example.com/1.jpg https://example.com/2.jpg \
 *     --caption "Swipe for the full checklist" --schedule
 *
 * Needs POST_YAPS_API_KEY (create one on the Agents page in Post Yaps).
 * Instagram settings: https://post.yaps.ai/docs/platforms/#instagram
 */
import { parseArgs } from "node:util";
import { PostYaps } from "post-yaps";

const { values, positionals: mediaUrls } = parseArgs({
  allowPositionals: true,
  options: {
    caption: { type: "string", default: "" },
    at: { type: "string" }, // ISO 8601, for example 2026-12-20T09:00:00Z
    schedule: { type: "boolean", default: false },
  },
});
if (mediaUrls.length < 2 || mediaUrls.length > 10) throw new Error("Pass 2 to 10 image or video URLs.");

const postYaps = new PostYaps({ baseUrl: process.env.POST_YAPS_BASE_URL });
const { channels } = await postYaps.channels.list();
const instagram = channels.find((channel) => channel.provider === "instagram" && !channel.disabled);
if (!instagram) throw new Error("Connect an Instagram professional account in Post Yaps first.");

const mediaIds: string[] = [];
for (const url of mediaUrls) mediaIds.push((await postYaps.media.fromUrl({ url })).id);

const draft = await postYaps.posts.quick({
  caption: values.caption,
  channelIds: [instagram.id],
  mediaIds,
  scheduledAt: values.at ?? tomorrowAtNine(),
  overrides: [{ channelId: instagram.id, settings: { post_type: "post" } }], // "story" takes one image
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
