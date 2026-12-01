# Post Yaps for AI agents

![Post Yaps](assets/post-yaps-400.png)

Draft, review, schedule and publish social posts to connected accounts on 11 networks.

[Post Yaps](https://post.yaps.ai) is a social publishing workspace. This repository holds the
configuration that connects an AI agent to it: the address of the hosted MCP server, plugin manifests
for the clients that read them, and the agent skill. It contains no product source code, and nothing
here runs on your machine.

With it, an agent can draft posts for several accounts at once, attach images and video, tailor the
caption per network, ask the workspace owner to review, schedule the approved revision, and read what
happened to each delivery. Publishing is available on LinkedIn, X, Pinterest, Discord, Telegram,
TikTok, Instagram, Facebook Pages, YouTube, Bluesky and Mastodon.

## What you need

- A Post Yaps account. Signing in and connecting accounts is free to try; drafting and publishing need
  the seven-day trial or a paid plan. Current prices: https://post.yaps.ai/pricing/
- An MCP client that supports remote servers over Streamable HTTP.

## Connect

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

Only what the agent sends in a tool call: the text of your drafts, the public URLs of media you ask it
to import, and the settings you choose. These go to `post.yaps.ai` over HTTPS and nowhere else. This
repository adds no telemetry.

- Privacy policy: https://post.yaps.ai/privacy/
- Terms: https://post.yaps.ai/terms/
- Delete your data: https://post.yaps.ai/delete-data/

## Files

| File | For |
| --- | --- |
| `.mcp.json` | Claude Code and any client that reads a project MCP file |
| `.claude-plugin/` | Claude Code plugin and marketplace manifests |
| `.cursor-plugin/`, `mcp.json` | Cursor plugin manifest and its MCP file |
| `gemini-extension.json`, `GEMINI.md` | Gemini CLI extension |
| `skills/post-yaps/SKILL.md` | The agent skill, the same text as https://post.yaps.ai/SKILL.md |
| `server.json` | The manifest published to the official MCP Registry |
| `llms-install.md` | Install notes written for an agent to follow |

## Support

Email support@yaps.ai, or see https://post.yaps.ai/support/. Post Yaps is made by
[Yaps](https://www.yaps.ai).

## Licence

MIT, for the files in this repository. The Post Yaps service itself is a paid hosted product and is
not open source.
