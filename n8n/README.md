# n8n-nodes-post-yaps

An [n8n](https://n8n.io) community node for [Post Yaps](https://post.yaps.ai): draft, schedule and
publish social posts to LinkedIn, X, TikTok, Instagram, Facebook Pages, Pinterest, YouTube, Bluesky,
Mastodon, Discord and Telegram from a workflow. It also works as a tool for n8n's AI Agent node.

## Install

In n8n, open **Settings → Community Nodes → Install** and enter `n8n-nodes-post-yaps`. For a
self-hosted instance from the command line, see
[installing community nodes](https://docs.n8n.io/integrations/community-nodes/installation/).

## Credentials

Create an automation key in Post Yaps under **Settings → Automation access**, choosing only the
permissions the workflow needs (for example, drafts only). In n8n, add a **Post Yaps API**
credential and paste the key. A Post Yaps trial or plan is needed to create drafts and publish.

## Operations

| Resource | Operations |
| --- | --- |
| Post | Create Draft, Get, Get Many, Request Review, Schedule, Add to Queue |
| Delivery | Get, Get Many, Cancel |
| Account | Get Many |
| Media | Import From URL |
| Workspace | Get |

**Create Draft never publishes.** **Schedule** and **Add to Queue** publish to real accounts, and both
need the draft's revision (the `post.revision` field of the Create Draft output), so a workflow can't
schedule a version nobody saw. Connecting accounts, approving posts and billing stay with a person in
the Post Yaps app.

A typical workflow: an RSS or spreadsheet trigger, then **Media → Import From URL** for the image, then
**Post → Create Draft** with the media ID, then **Post → Request Review** so the owner approves it in
Post Yaps.

## Links

- API reference: https://post.yaps.ai/docs/reference/
- The MCP server, command-line tool and client libraries: https://github.com/richawo/post-yaps
- Support: support@yaps.ai

## Licence

MIT
