/**
 * Post a TikTok photo carousel (slideshow) with the Post Yaps API, in TypeScript.
 *
 * Imports 1 to 35 images from public HTTPS URLs in the order given, saves a TikTok draft
 * and, with --schedule, schedules it. Without --privacy the carousel goes to the creator's
 * TikTok inbox to finish in the app. For Direct Post, pass the privacy level the creator
 * chose and --music-consent once they have agreed to TikTok's Music Usage Confirmation.
 *
 *   npx tsx tiktok-carousel.ts https://example.com/1.jpg https://example.com/2.jpg \
 *     --caption "3 study habits that stuck" --privacy SELF_ONLY --music-consent --schedule
 *
 * Needs POST_YAPS_API_KEY (create one on the Agents page in Post Yaps) and a connected TikTok
 * account. TikTok settings: https://post.yaps.ai/docs/platforms/#tiktok
 */
import { parseArgs } from "node:util";
import { PostYaps } from "post-yaps";

const { values, positionals: imageUrls } = parseArgs({
  allowPositionals: true,
  options: {
    caption: { type: "string", default: "" },
    at: { type: "string" }, // ISO 8601, for example 2026-12-20T09:00:00Z
    privacy: { type: "string" }, // PUBLIC_TO_EVERYONE, MUTUAL_FOLLOW_FRIENDS, FOLLOWER_OF_CREATOR or SELF_ONLY
    "music-consent": { type: "boolean", default: false },
    schedule: { type: "boolean", default: false },
  },
});
if (imageUrls.length === 0) throw new Error("Pass at least one image URL.");

const postYaps = new PostYaps({ baseUrl: process.env.POST_YAPS_BASE_URL });
const { channels } = await postYaps.channels.list();
const tiktok = channels.find((channel) => channel.provider === "tiktok" && !channel.disabled);
if (!tiktok) throw new Error("Connect a TikTok account in Post Yaps first.");

const mediaIds: string[] = [];
for (const url of imageUrls) mediaIds.push((await postYaps.media.fromUrl({ url })).id);

const settings = values.privacy
  ? { content_posting_method: "DIRECT_POST", privacy_level: values.privacy, musicConsent: values["music-consent"] }
  : { content_posting_method: "UPLOAD" }; // the creator's TikTok inbox

const draft = await postYaps.posts.quick({
  caption: values.caption,
  channelIds: [tiktok.id],
  mediaIds,
  scheduledAt: values.at ?? tomorrowAtNine(),
  overrides: [{ channelId: tiktok.id, settings }],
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
