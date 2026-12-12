/**
 * Post to every connected social account at once with the Post Yaps API, in TypeScript.
 *
 * Saves one draft for every connected account (up to 30), with an optional image and a
 * shorter caption for X and Bluesky, then lists what each network still needs. Networks
 * with required choices (TikTok privacy, YouTube visibility, the Pinterest board) report
 * them as issues instead of guessing. With --schedule it schedules once nothing is missing.
 *
 *   npx tsx cross-post.ts --caption "We shipped dark mode. Here is what changed and why..." \
 *     --short "Dark mode is here." --image https://example.com/shot.png
 *
 * Needs POST_YAPS_API_KEY (create one on the Agents page in Post Yaps).
 * Every network's rules: https://post.yaps.ai/docs/platforms/
 */
import { parseArgs } from "node:util";
import { PostYaps } from "post-yaps";

const { values } = parseArgs({
  options: {
    caption: { type: "string" },
    short: { type: "string" }, // used for X and Bluesky
    image: { type: "string" },
    at: { type: "string" }, // ISO 8601, for example 2026-12-20T09:00:00Z
    schedule: { type: "boolean", default: false },
  },
});
if (!values.caption) throw new Error("Pass --caption.");

const postYaps = new PostYaps({ baseUrl: process.env.POST_YAPS_BASE_URL });
const { channels } = await postYaps.channels.list();
const accounts = channels.filter((channel) => !channel.disabled).slice(0, 30);
if (accounts.length === 0) throw new Error("Connect at least one account in Post Yaps first.");

const mediaIds = values.image ? [(await postYaps.media.fromUrl({ url: values.image })).id] : [];
const short = values.short;

const draft = await postYaps.posts.quick({
  caption: values.caption,
  channelIds: accounts.map((account) => account.id),
  mediaIds,
  scheduledAt: values.at ?? tomorrowAtNine(),
  overrides: short
    ? accounts.filter((account) => account.provider === "x" || account.provider === "bluesky").map((account) => ({ channelId: account.id, caption: short }))
    : [],
});

console.log(`Draft saved for ${accounts.length} accounts: ${draft.post.id}`);
for (const issue of draft.issues) {
  const account = accounts.find((candidate) => candidate.id === issue.channelId);
  console.log(`To fix${account ? ` on ${account.provider} (${account.name})` : ""}: ${issue.message}`);
}
if (values.schedule && draft.issues.length === 0) {
  // Scheduling publishes to every real account at the saved time.
  await postYaps.posts.schedule(draft.post.id, { revision: draft.post.revision });
  console.log(`Scheduled for ${draft.post.scheduledAt}.`);
} else if (!values.schedule) {
  console.log("Not scheduled. Fix the issues in the Post Yaps app, or run again with --schedule.");
}

function tomorrowAtNine(): string {
  const now = new Date();
  return new Date(Date.UTC(now.getUTCFullYear(), now.getUTCMonth(), now.getUTCDate() + 1, 9)).toISOString();
}
