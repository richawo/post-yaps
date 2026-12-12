/**
 * Post to Bluesky with images and alt text with the Post Yaps API, in TypeScript.
 *
 * Imports up to 4 images from public HTTPS URLs, gives each the alt text you pass (in the
 * same order), saves a Bluesky draft and, with --schedule, schedules it.
 *
 *   npx tsx bluesky-post.ts --caption "New desk, who dis" \
 *     --image https://example.com/desk.jpg --alt "A white desk by a window" --schedule
 *
 * Needs POST_YAPS_API_KEY (create one on the Agents page in Post Yaps) and a connected Bluesky
 * account. Bluesky settings: https://post.yaps.ai/docs/platforms/#bluesky
 */
import { parseArgs } from "node:util";
import { PostYaps } from "post-yaps";

const { values } = parseArgs({
  options: {
    caption: { type: "string" }, // up to 300 characters
    image: { type: "string", multiple: true, default: [] },
    alt: { type: "string", multiple: true, default: [] },
    at: { type: "string" }, // ISO 8601, for example 2026-12-20T09:00:00Z
    schedule: { type: "boolean", default: false },
  },
});
if (!values.caption) throw new Error("Pass --caption.");
if (values.image.length > 4) throw new Error("Bluesky takes up to 4 images.");

const postYaps = new PostYaps({ baseUrl: process.env.POST_YAPS_BASE_URL });
const { channels } = await postYaps.channels.list();
const bluesky = channels.find((channel) => channel.provider === "bluesky" && !channel.disabled);
if (!bluesky) throw new Error("Connect a Bluesky account in Post Yaps first.");

const mediaIds: string[] = [];
const altTexts: Record<string, string> = {};
for (const [index, url] of values.image.entries()) {
  const { id } = await postYaps.media.fromUrl({ url });
  mediaIds.push(id);
  if (values.alt[index]) altTexts[id] = values.alt[index];
}

const draft = await postYaps.posts.quick({
  caption: values.caption,
  channelIds: [bluesky.id],
  mediaIds,
  scheduledAt: values.at ?? tomorrowAtNine(),
  overrides: [{ channelId: bluesky.id, settings: { altTexts } }],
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
