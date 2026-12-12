# Post Yaps: social media API and scheduler for AI agents

![Post Yaps](assets/post-yaps-400.png)

**[Post Yaps](https://post.yaps.ai) is a social media scheduling API, MCP server and CLI built for AI
agents.** An agent drafts a post once, tailors it per account, and Post Yaps schedules and publishes
it to TikTok, Instagram, LinkedIn, X (Twitter), YouTube, Facebook Pages, Pinterest, Bluesky,
Mastodon, Discord and Telegram through each network's official API.

This repository is everything that runs on your side, MIT licensed: SDKs for TypeScript, Python, Go,
PHP, Ruby, Rust and .NET, the `post-yaps` command-line tool, an n8n node, and the plugin files that
connect Claude Code, Codex, Cursor, VS Code, Gemini CLI and Windsurf to the hosted MCP server.

## Why agents use it

- **One API for 11 networks.** Up to 30 accounts per post, with a separate caption and settings for
  each account. Images, video and multi-image carousels.
- **Safe to leave running.** Keys can be limited to drafting. The workspace owner can review a post
  before it goes out. Every create and schedule call takes an idempotency key, so a retry never posts
  twice. Official platform APIs only: no browser automation or shared passwords.
- **Carousels built in.** The Post Yaps app includes a carousel studio, and the API publishes
  multi-image carousels to TikTok, Instagram and the other networks that support them.
- **Works where agents already are.** A hosted MCP server with OAuth sign-in, an agent skill, a CLI
  with JSON output, typed SDKs and webhooks for delivery results.
- **Priced by posts sent, not accounts connected.** Plans and limits: https://post.yaps.ai/pricing/

## Install

| Where | Command |
| --- | --- |
| Any AI tool on this machine | `npx post-yaps setup` |
| Homebrew | `brew install richawo/tap/post-yaps` |
| macOS or Linux | `curl -fsSL https://post.yaps.ai/install.sh \| sh` |
| Node, Bun, Deno, Workers | `npm install post-yaps` |
| Python | `pip install post-yaps` or `uv add post-yaps` |

`post-yaps setup` adds the MCP server to Claude Code, Codex CLI, Gemini CLI, Cursor, VS Code and
Windsurf if it finds them, and tells you how to add it to the Claude app. Each tool signs in to Post
Yaps the first time it connects, so no key is written to disk.

```bash
post-yaps login                       # paste an automation key, for scripts and CI
post-yaps accounts
post-yaps draft "Dark mode is here." --to linkedin --to x --media ./shot.png --at 2026-12-20T09:00:00Z
post-yaps schedule <post id> --yes    # publishes to real accounts
post-yaps api GET /workspace          # any endpoint, JSON out
```

## SDKs

Every SDK covers the whole [API reference](https://post.yaps.ai/docs/reference/) with the same
method names, retries that reuse the idempotency key, upload helpers and webhook verification.

| Language | Install | Docs |
| --- | --- | --- |
| TypeScript / JavaScript | `npm install post-yaps` | [typescript/](typescript/README.md) |
| Python | `pip install post-yaps` | [python/](python/README.md) |
| Go | `go get github.com/richawo/post-yaps/go` | [go/](go/README.md) |
| PHP | `composer require yaps/post-yaps` | [php/](php/README.md) |
| Ruby | `gem install post_yaps` | [ruby/](ruby/README.md) |
| Rust | `cargo add post-yaps` | [rust/](rust/README.md) |
| .NET (C#) | `dotnet add package PostYaps` | [dotnet/](dotnet/README.md) |
| n8n | Community node `n8n-nodes-post-yaps` | [n8n/](n8n/README.md) |

## Examples

Copy-paste scripts in TypeScript and Python for the common jobs: a
[TikTok photo carousel](examples/typescript/tiktok-carousel.ts), an
[Instagram carousel](examples/typescript/instagram-carousel.ts), a
[scheduled LinkedIn post](examples/typescript/linkedin-post.ts), an
[X post or thread](examples/typescript/x-post.ts), a [YouTube Short](examples/typescript/youtube-short.ts),
a [Pinterest Pin](examples/typescript/pinterest-pin.ts), a [Bluesky post with alt text](examples/typescript/bluesky-post.ts),
[cross-posting to every account](examples/typescript/cross-post.ts) and a
[webhook receiver](examples/typescript/webhook-server.ts). See [examples/](examples/README.md) for
the Python versions and how to run them.

## Common questions

**How do I let Claude Code, Codex or Cursor post to social media?** Run `npx post-yaps setup`. It
adds the Post Yaps MCP server to each tool it finds. The first time the agent connects, you sign in
and choose whether it may only read, draft, or draft and schedule.

**Is there an API to schedule TikTok and Instagram carousels?** Yes. Upload the images, or import
them from URLs, then create one post with the media in order and schedule it. See
https://post.yaps.ai/docs/posts/ and https://post.yaps.ai/docs/media/

**How do I stop an agent posting twice when it retries?** Send the same `Idempotency-Key` on the
retry. The SDKs do this for you and replay the original result instead of creating a second post.

**Can an agent publish without a human checking?** Only if you allow it. Keys and MCP sessions can be
limited to drafts, and a workspace can require owner approval before anything is published.

**How do I know a post actually went out?** Read the post's deliveries, or subscribe to webhooks.
Each account gets its own result, with the network's post URL once it is live.

## What you need

- A Post Yaps account. Signing in and connecting accounts is free to try; drafting and publishing need
  the seven-day trial or a paid plan. Current prices: https://post.yaps.ai/pricing/
- For the MCP route, a client that supports remote servers over Streamable HTTP. For the command
  line or the libraries, an automation key from Settings, Automation access.

## Connect an MCP client by hand

The server is at:

```
https://post.yaps.ai/mcp
```

Sign-in is OAuth 2.1 with dynamic client registration, so most clients need only the URL. You sign in
to Post Yaps in your browser, choose the workspace and choose what the agent may do: read only, draft,
or draft and schedule. Access expires after the period you pick and can be revoked in Post Yaps at any
time.

| Client | How |
| --- | --- |
| Claude (web, desktop, mobile) | Customize, Connectors, Add custom connector, then paste the URL |
| Claude Code | `claude mcp add --transport http post-yaps https://post.yaps.ai/mcp`, or `claude plugin marketplace add richawo/post-yaps` then `claude plugin install post-yaps@post-yaps` |
| Cursor, VS Code, Goose | One-click links on https://post.yaps.ai/docs/mcp/ |
| Gemini CLI | `gemini extensions install https://github.com/richawo/post-yaps` |
| Any other client | Copy `.mcp.json` from this repository |

Clients without OAuth can use an automation key created in the Post Yaps app as a bearer token. See
https://post.yaps.ai/docs/authentication/

The skill alone installs with `npx skills add https://post.yaps.ai`.

## What the agent can and cannot do

- Drafts never publish on their own. Scheduling is a separate step, needs a connection you gave
  scheduling permission to, and still follows the workspace's approval rules.
- Connecting a social account, approving a post and managing access stay with a person in the Post
  Yaps app. The agent can hand you a link; it cannot do these for you.
- The server has 52 tools, each marked as read-only or not, and as destructive or not. The current
  list is at https://post.yaps.ai/docs/mcp/. AI image generation is offered to automation keys only.

## What leaves your machine

Only what you or the agent send: the text of your drafts, the media you upload or the public URLs you
ask it to import, and the settings you choose. These go to `post.yaps.ai` over HTTPS and nowhere else.
The clients add no telemetry; the command-line tool identifies itself with a `post-yaps-cli/<version>`
user agent.

- Privacy policy: https://post.yaps.ai/privacy/
- Terms: https://post.yaps.ai/terms/
- Delete your data: https://post.yaps.ai/delete-data/

## Files

| File | For |
| --- | --- |
| `typescript/` | The `post-yaps` npm package: client library and command-line tool |
| `python/` | The `post-yaps` PyPI package |
| `go/`, `php/`, `ruby/`, `rust/`, `dotnet/` | The Go module, Composer, RubyGems, crates.io and NuGet packages |
| `n8n/` | The `n8n-nodes-post-yaps` community node |
| `openapi.json` | The API contract the SDKs are generated from (`bun scripts/generate.ts`, `bun scripts/generate-clients.ts`) |
| `install.sh` | The macOS and Linux installer for the command-line tool |
| `.mcp.json` | Claude Code and any client that reads a project MCP file |
| `.claude-plugin/` | Claude Code plugin and marketplace manifests |
| `.cursor-plugin/`, `mcp.json` | Cursor plugin manifest and its MCP file |
| `gemini-extension.json`, `GEMINI.md` | Gemini CLI extension |
| `skills/post-yaps/SKILL.md` | The agent skill, the same text as https://post.yaps.ai/SKILL.md |
| `server.json` | The manifest published to the official MCP Registry |
| `llms-install.md` | Install notes written for an agent to follow |
| `examples/` | Runnable TypeScript and Python scripts for each network, tested in CI |
| `CHANGELOG.md` | What changed in each release |
| `CONTRIBUTING.md`, `SECURITY.md` | How to contribute, and how to report a vulnerability privately |

## Support

Email support@yaps.ai, or see https://post.yaps.ai/support/. Post Yaps is made by
[Yaps](https://www.yaps.ai).

## Licence

MIT, for everything in this repository. The Post Yaps service itself is a paid hosted product.
