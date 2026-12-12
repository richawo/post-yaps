/**
 * Schedule a LinkedIn post with the Post Yaps API, in TypeScript.
 *
 * Saves a LinkedIn draft with optional images (several images become a multi-image post)
 * and, with --schedule, schedules it for the time you give.
 *
 *   npx tsx linkedin-post.ts --caption "We shipped dark mode today." \
 *     --image https://example.com/screenshot.png --at 2026-12-20T09:00:00Z --schedule
 *
 * Needs POST_YAPS_API_KEY (create one on the Agents page in Post Yaps) and a connected LinkedIn
 * profile. LinkedIn settings: https://post.yaps.ai/docs/platforms/#linkedin
 */
import { parseArgs } from "node:util";
import { PostYaps } from "post-yaps";

const { values } = parseArgs({
  options: {
    caption: { type: "string" },
    image: { type: "string", multiple: true, default: [] },
    at: { type: "string" }, // ISO 8601, for example 2026-12-20T09:00:00Z
    schedule: { type: "boolean", default: false },
  },
});
if (!values.caption) throw new Error("Pass --caption.");

const postYaps = new PostYaps({ baseUrl: process.env.POST_YAPS_BASE_URL });
const { channels } = await postYaps.channels.list();
const linkedin = channels.find((channel) => channel.provider === "linkedin" && !channel.disabled);
if (!linkedin) throw new Error("Connect a LinkedIn profile in Post Yaps first.");

const mediaIds: string[] = [];
for (const url of values.image) mediaIds.push((await postYaps.media.fromUrl({ url })).id);

const draft = await postYaps.posts.quick({
  caption: values.caption, // up to 3,000 characters
  channelIds: [linkedin.id],
  mediaIds,
  scheduledAt: values.at ?? tomorrowAtNine(),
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
