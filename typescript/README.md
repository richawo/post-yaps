# Post Yaps TypeScript SDK and CLI: social media API for AI agents

**Post Yaps is a social media API and scheduler for AI agents.** Draft, schedule and publish posts to TikTok, Instagram, LinkedIn, X (Twitter), YouTube, Facebook Pages, Pinterest, Bluesky, Mastodon, Discord and Telegram through one API, with per-account captions, carousels, owner review and idempotent retries.

This package is the official TypeScript/JavaScript SDK and the `post-yaps` command-line tool. It runs on Node, Bun, Deno and Cloudflare Workers, and `npx post-yaps setup` connects Claude Code, Codex, Cursor, VS Code, Gemini CLI and Windsurf to the Post Yaps MCP server. Docs: https://post.yaps.ai/docs/ · API reference: https://post.yaps.ai/docs/reference/

## Command line

```bash
npx post-yaps setup                 # add Post Yaps to Claude Code, Codex, Cursor, VS Code, Gemini CLI, Windsurf
npx post-yaps login                 # paste an automation key; saved readable only by you
npx post-yaps accounts
npx post-yaps draft "Dark mode is here." --to linkedin --to x --media ./shot.png --at 2026-12-20T09:00:00Z
npx post-yaps schedule <post id> --yes   # publishes to real accounts
npx post-yaps api GET /workspace    # any endpoint, JSON out
```

Every command takes `--json` for machine-readable output. `draft` never publishes; `schedule` and `queue` need `--yes` (or a typed confirmation in a terminal). `POST_YAPS_API_KEY` overrides the saved key. Run `npx post-yaps --help` for the rest.

## Library

The official TypeScript client for the [Post Yaps API](https://post.yaps.ai/docs/). Plan, create and schedule social posts across connected accounts. It works in Node 20+, Bun, Deno, Cloudflare Workers and other runtimes with `fetch` and Web Crypto. It has no runtime dependencies.

```bash
npm install post-yaps
```

```ts
import { PostYaps } from "post-yaps";

const postYaps = new PostYaps({ apiKey: process.env.POST_YAPS_API_KEY });

const { channels } = await postYaps.channels.list();
const draft = await postYaps.posts.quick({
  caption: "Dark mode is here.",
  channelIds: [channels[0].id],
  scheduledAt: "2026-11-03T09:00:00Z",
});

if (draft.issues.length === 0) {
  // Scheduling publishes to real accounts. Get the user's explicit approval first.
  await postYaps.posts.schedule(draft.post.id, { revision: draft.post.revision });
}
```

Create a key in Post Yaps under **Settings → Automation access**. `new PostYaps()` reads `POST_YAPS_API_KEY` when you omit `apiKey`.

## Retries and idempotency

Calls that create or schedule (`posts.quick`, `posts.create`, `posts.schedule`, `posts.plan` and the batch versions) send a fresh `Idempotency-Key` automatically. The client retries rate limits (honouring `Retry-After`), server errors and network failures only for reads and for these keyed calls, reusing the same key so the server returns the original result instead of creating a duplicate. Calls that spend quota, such as `captions.assist` and `media.generate`, are never retried automatically.

If you lose a response, retry with the key from the error:

```ts
import { PostYapsError } from "post-yaps";

try {
  await postYaps.posts.schedule(id, { revision });
} catch (error) {
  if (error instanceof PostYapsError) console.log(error.status, error.message, error.issues, error.idempotencyKey);
}
```

## Webhooks

```ts
import { verifyWebhook } from "post-yaps";

export async function handle(request: Request) {
  const event = await verifyWebhook(await request.text(), request.headers, process.env.POST_YAPS_WEBHOOK_SECRET!);
  if (event.type === "delivery.published") console.log(event.data.remoteUrl);
  return new Response(null, { status: 204 });
}
```

`verifyWebhook` checks the `Post-Yaps-Signature` HMAC and rejects timestamps more than five minutes old. Delivery is at least once, so deduplicate on the `Post-Yaps-Delivery` header.

## Everything else

Each resource (`workspace`, `channels`, `posts`, `deliveries`, `reviews`, `rhythms`, `postingQueue`, `media`, `stock`, `captions`, `insights`, `progress`, `webhooks`) mirrors the [API reference](https://post.yaps.ai/docs/reference/). `media.upload(file, { width, height })` runs the whole multipart upload. Request and response types are exported by name, for example `Post`, `Delivery` and `QuickPostResult`.

This client is generated from the [OpenAPI contract](https://post.yaps.ai/api/v1/openapi.json). Versions stay `0.x` while response types are still being added to every operation.
