# Social media API examples: TikTok, Instagram, LinkedIn, X, YouTube, Pinterest, Bluesky

Copy-paste scripts for posting to social media from code with the
[Post Yaps social media API](https://post.yaps.ai/developers/), in **TypeScript** and **Python**.
Each one is a single file: import media from a URL, save a draft, and schedule it only when you
pass `--schedule`.

| Task | TypeScript | Python |
| --- | --- | --- |
| Post a TikTok photo carousel (slideshow) through the API | [tiktok-carousel.ts](typescript/tiktok-carousel.ts) | [tiktok_carousel.py](python/tiktok_carousel.py) |
| Post an Instagram carousel through the API | [instagram-carousel.ts](typescript/instagram-carousel.ts) | [instagram_carousel.py](python/instagram_carousel.py) |
| Schedule a LinkedIn post with images | [linkedin-post.ts](typescript/linkedin-post.ts) | [linkedin_post.py](python/linkedin_post.py) |
| Post to X (Twitter) with images, or as a thread | [x-post.ts](typescript/x-post.ts) | [x_post.py](python/x_post.py) |
| Upload a YouTube Short | [youtube-short.ts](typescript/youtube-short.ts) | [youtube_short.py](python/youtube_short.py) |
| Create a Pinterest Pin on a chosen board | [pinterest-pin.ts](typescript/pinterest-pin.ts) | [pinterest_pin.py](python/pinterest_pin.py) |
| Post to Bluesky with images and alt text | [bluesky-post.ts](typescript/bluesky-post.ts) | [bluesky_post.py](python/bluesky_post.py) |
| Cross-post to every connected account at once | [cross-post.ts](typescript/cross-post.ts) | [cross_post.py](python/cross_post.py) |
| Receive a webhook when a post is published or fails | [webhook-server.ts](typescript/webhook-server.ts) | [webhook_server.py](python/webhook_server.py) |

Facebook Pages, Mastodon, Discord and Telegram work the same way: change the `provider` the
script looks for, and add any settings listed for that network on the
[platforms page](https://post.yaps.ai/docs/platforms/).

## Run one

1. Create a Post Yaps account at [post.yaps.ai](https://post.yaps.ai) and connect the social
   accounts you want to post to.
2. Create an automation key under **Settings, Automation access**. A draft-only key is enough
   until you want to schedule.
3. Run the script:

```bash
export POST_YAPS_API_KEY=...

# TypeScript (Node 20+)
npm install post-yaps
npx tsx tiktok-carousel.ts https://example.com/1.jpg https://example.com/2.jpg --caption "3 study habits"

# Python 3.11+
pip install post-yaps
python tiktok_carousel.py https://example.com/1.jpg https://example.com/2.jpg --caption "3 study habits"
```

Every script prints the draft id and anything the network still needs, such as a TikTok
privacy level or a YouTube visibility. The draft also appears on your Post Yaps calendar, so a
person can review and schedule it there instead.

## What the scripts do not decide for you

Some choices belong to the account owner, so the scripts never pick a default for them: TikTok
privacy and music consent for Direct Post, YouTube visibility and the "made for kids"
declaration, and the Pinterest board. Pass them as options, or leave them out and the draft is
saved with an issue that says what to add.

Scheduling publishes to real accounts. Only pass `--schedule` when you mean it.

## Other languages and agents

The same calls exist in the [Go, PHP, Ruby, Rust and .NET SDKs](../README.md#sdks), with the
same method names. To let an AI agent such as Claude Code, Codex or Cursor post for you instead
of writing a script, run `npx post-yaps setup` to add the Post Yaps MCP server.

## How these are tested

`bun examples/test/run.ts` runs every script, in both languages, against a local stand-in for
the API. It checks each request against `openapi.json` and each platform setting against the
documented keys and values, and checks the webhook servers accept a signed event and refuse a
tampered one. CI runs it on every change. Nothing reaches post.yaps.ai.
