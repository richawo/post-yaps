/**
 * Create a Pinterest Pin with the Post Yaps API, in TypeScript.
 *
 * Imports one image from a public HTTPS URL, saves a Pin for the board you choose, with an
 * optional title, destination link and alt text, and, with --schedule, schedules it.
 * Run it without --board to list your public boards and their ids.
 *
 *   npx tsx pinterest-pin.ts https://example.com/pin.jpg
 *   npx tsx pinterest-pin.ts https://example.com/pin.jpg --board 123456789 \
 *     --title "Small desk setup ideas" --link https://example.com/desks --alt "A white desk by a window" --schedule
 *
 * Needs POST_YAPS_API_KEY (create one on the Agents page in Post Yaps) and a connected Pinterest
 * account. Pinterest settings: https://post.yaps.ai/docs/platforms/#pinterest
 */
import { parseArgs } from "node:util";
import { PostYaps } from "post-yaps";

const { values, positionals } = parseArgs({
  allowPositionals: true,
  options: {
    board: { type: "string" },
    title: { type: "string" },
    link: { type: "string" },
    alt: { type: "string" },
    caption: { type: "string", default: "" }, // the Pin description, up to 800 characters
    at: { type: "string" }, // ISO 8601, for example 2026-12-20T09:00:00Z
    schedule: { type: "boolean", default: false },
  },
});
const [imageUrl] = positionals;
if (!imageUrl) throw new Error("Pass an image URL.");

const postYaps = new PostYaps({ baseUrl: process.env.POST_YAPS_BASE_URL });
const { channels } = await postYaps.channels.list();
const pinterest = channels.find((channel) => channel.provider === "pinterest" && !channel.disabled);
if (!pinterest) throw new Error("Connect a Pinterest account in Post Yaps first.");

if (!values.board) {
  const boards = (await postYaps.channels.pinterestBoards(pinterest.id)) as { items: { id: string; name: string }[] };
  console.log("Choose a board and pass its id with --board:");
  for (const board of boards.items) console.log(`  ${board.id}  ${board.name}`);
  process.exit(0);
}

const image = await postYaps.media.fromUrl({ url: imageUrl });

const settings: Record<string, string> = { boardId: values.board };
if (values.title) settings.title = values.title;
if (values.link) settings.link = values.link;
if (values.alt) settings.altText = values.alt;

const draft = await postYaps.posts.quick({
  caption: values.caption,
  channelIds: [pinterest.id],
  mediaIds: [image.id],
  scheduledAt: values.at ?? tomorrowAtNine(),
  overrides: [{ channelId: pinterest.id, settings }],
});

console.log(`Draft saved: ${draft.post.id}`);
for (const issue of draft.issues) console.log(`To fix: ${issue.message}`);
if (values.schedule && draft.issues.length === 0) {
  // Scheduling publishes to the real board at the saved time.
  await postYaps.posts.schedule(draft.post.id, { revision: draft.post.revision });
  console.log(`Scheduled for ${draft.post.scheduledAt}.`);
} else if (!values.schedule) {
  console.log("Not scheduled. Run again with --schedule, or schedule it in the Post Yaps app.");
}

function tomorrowAtNine(): string {
  const now = new Date();
  return new Date(Date.UTC(now.getUTCFullYear(), now.getUTCMonth(), now.getUTCDate() + 1, 9)).toISOString();
}
