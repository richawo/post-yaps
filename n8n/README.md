# Post Yaps for n8n: social media scheduling and publishing node

**Post Yaps is a social media API and scheduler for AI agents.** This community node lets n8n workflows and AI Agent nodes draft, schedule and publish posts to TikTok, Instagram, LinkedIn, X (Twitter), YouTube, Facebook Pages, Pinterest, Bluesky, Mastodon, Discord and Telegram, and read back each delivery's result.

## Operations

| Resource | Operations |
| --- | --- |
| Post | Create Draft, Create Draft From Document, Create Many Drafts, Import Drafts, Import From Feed, Get, Get Many, Update, Archive, Restore, Check Before Scheduling, Get Analytics, Request Review, Plan Times, Schedule, Schedule Many, Add to Queue |
| Delivery | Get, Get Many, Cancel, Reschedule |
| Account | Get Many, Get Settings, Get Feed, Get Pinterest Boards |
| Media | Import From URL, Get Many, Generate Image, Get AI Usage, Move to Trash, Restore |
| Review | Get Many |
| Rhythm | Get Many, Create or Update, Preview Times, Archive, Restore |
| Posting Queue | Get, Replace |
| Insight | Get Report, Get History |
| Caption | Suggest, Get Usage |
| Stock Photo | Search |
| Allowance | Get, Forecast |
| Progress | Get |
| Webhook | Create, Get Many, Delete, Send Test, Get Deliveries |
| Setup | Get, Get Connect Link, Read Brand From Website, Save Answers |
| Workspace | Get |

**Creating, importing, updating and planning drafts never publishes.** **Schedule**, **Schedule Many**
and **Add to Queue** publish to real accounts, and they need each draft's revision (the `revision`
field of the Get or Create Draft output), so a workflow can't schedule a version nobody saw.
Connecting accounts, approving reviews and billing stay with a person in the Post Yaps app.

Fields that take a list of objects, such as per-account targets or a batch of drafts, are JSON fields
with an example as the default value. The field names match the
[API reference](https://post.yaps.ai/docs/reference/). Calls that need an `Idempotency-Key` get a new
one on every run.

Reads that page with a cursor (Account → Get Feed, Media → Get Many, Review → Get Many, Insight → Get
History) return the whole response, so the next cursor is in the output for the following call.

A typical workflow: an RSS or spreadsheet trigger, then **Media → Import From URL** for the image, then
**Post → Create Draft** with the media ID, then **Post → Request Review** so the owner approves it in
Post Yaps.

### Not in this node

These API operations move raw file bytes, which a declarative n8n node can't send or return:

| Operation | Instead |
| --- | --- |
| `POST /media`, `PUT /media/{id}/parts/{number}`, `POST /media/{id}/complete` (multipart upload) | **Media → Import From URL** covers images up to 20 MB and MP4s up to 512 MB at a public HTTPS URL |
| `GET /media/{id}/file` (download a file's bytes) | HTTP Request node |

To call them, use n8n's **HTTP Request** node with **Authentication → Predefined Credential Type →
Post Yaps API** and the base URL `https://post.yaps.ai/api/v1`.

## Install

In n8n, open **Settings → Community Nodes → Install** and enter `n8n-nodes-post-yaps`. For a
self-hosted instance from the command line, see
[installing community nodes](https://docs.n8n.io/integrations/community-nodes/installation/).

## Credentials

Create an automation key in Post Yaps under **Settings → Automation access**, choosing only the
permissions the workflow needs (for example, drafts only). In n8n, add a **Post Yaps API**
credential and paste the key. A Post Yaps trial or plan is needed to create drafts and publish.

## Links

- API reference: https://post.yaps.ai/docs/reference/
- The MCP server, command-line tool and client libraries: https://github.com/richawo/post-yaps
- Support: support@yaps.ai

## Licence

MIT
