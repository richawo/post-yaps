/**
 * Upload a YouTube Short (or any YouTube video) with the Post Yaps API, in TypeScript.
 *
 * Imports one MP4 from a public HTTPS URL, saves a YouTube draft with the title, visibility
 * and audience you choose, and, with --schedule, schedules it. A vertical video of up to
 * three minutes is published as a Short. YouTube needs the visibility and the "made for
 * kids" answer from the channel owner, so there are no defaults for either.
 *
 *   npx tsx youtube-short.ts https://example.com/short.mp4 --title "Dark mode in 30 seconds" \
 *     --visibility unlisted --made-for-kids no --caption "#shorts" --schedule
 *
 * Needs POST_YAPS_API_KEY (create one on the Agents page in Post Yaps) and a connected YouTube
 * channel. YouTube settings: https://post.yaps.ai/docs/platforms/#youtube
 */
import { parseArgs } from "node:util";
import { PostYaps } from "post-yaps";

const { values, positionals } = parseArgs({
  allowPositionals: true,
  options: {
    title: { type: "string" }, // 2 to 100 characters
    visibility: { type: "string" }, // private, unlisted or public
    "made-for-kids": { type: "string" }, // yes or no
    caption: { type: "string", default: "" }, // the video description
    tag: { type: "string", multiple: true, default: [] },
    at: { type: "string" }, // ISO 8601, for example 2026-12-20T09:00:00Z
    schedule: { type: "boolean", default: false },
  },
});
const [videoUrl] = positionals;
if (!videoUrl || !values.title || !values.visibility || !values["made-for-kids"]) {
  throw new Error("Pass a video URL, --title, --visibility and --made-for-kids.");
}

const postYaps = new PostYaps({ baseUrl: process.env.POST_YAPS_BASE_URL });
const { channels } = await postYaps.channels.list();
const youtube = channels.find((channel) => channel.provider === "youtube" && !channel.disabled);
if (!youtube) throw new Error("Connect a YouTube channel in Post Yaps first.");

const video = await postYaps.media.fromUrl({ url: videoUrl });

const draft = await postYaps.posts.quick({
  caption: values.caption,
  channelIds: [youtube.id],
  mediaIds: [video.id],
  scheduledAt: values.at ?? tomorrowAtNine(),
  overrides: [{
    channelId: youtube.id,
    settings: { title: values.title, type: values.visibility, selfDeclaredMadeForKids: values["made-for-kids"], tags: values.tag },
  }],
});

console.log(`Draft saved: ${draft.post.id}`);
for (const issue of draft.issues) console.log(`To fix: ${issue.message}`);
if (values.schedule && draft.issues.length === 0) {
  // Scheduling publishes to the real channel at the saved time.
  await postYaps.posts.schedule(draft.post.id, { revision: draft.post.revision });
  console.log(`Scheduled for ${draft.post.scheduledAt}.`);
} else if (!values.schedule) {
  console.log("Not scheduled. Run again with --schedule, or schedule it in the Post Yaps app.");
}

function tomorrowAtNine(): string {
  const now = new Date();
  return new Date(Date.UTC(now.getUTCFullYear(), now.getUTCMonth(), now.getUTCDate() + 1, 9)).toISOString();
}
