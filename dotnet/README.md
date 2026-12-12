# Post Yaps .NET SDK: social media API for AI agents

**Post Yaps is a social media API and scheduler for AI agents.** Draft, schedule and publish posts to TikTok, Instagram, LinkedIn, X (Twitter), YouTube, Facebook Pages, Pinterest, Bluesky, Mastodon, Discord and Telegram through one API, with per-account captions, carousels, owner review and idempotent retries.

This package is the official .NET (C#) SDK. .NET 8+, no dependencies. Docs: https://post.yaps.ai/docs/ · API reference: https://post.yaps.ai/docs/reference/

```bash
dotnet add package PostYaps
```

```csharp
using PostYaps;

var client = new PostYapsClient(); // reads POST_YAPS_API_KEY

var channels = await client.Channels.ListAsync();
var first = channels.GetProperty("channels")[0].GetProperty("id").GetString();

var draft = await client.Posts.QuickAsync(new
{
    caption = "Dark mode is here.",
    channelIds = new[] { first },
    scheduledAt = "2026-12-20T09:00:00Z",
});

if (draft.GetProperty("issues").GetArrayLength() == 0)
{
    // Scheduling publishes to real accounts. Get the user's explicit approval first.
    var post = draft.GetProperty("post");
    await client.Posts.ScheduleAsync(post.GetProperty("id").GetString()!, new { revision = post.GetProperty("revision").GetInt32() });
}
```

Create a key in Post Yaps under **Settings → Automation access**.

Every operation in the [API reference](https://post.yaps.ai/docs/reference/) has a method, grouped
the same way as the other official clients: `client.Posts.QuickAsync`, `client.Media.FromUrlAsync`,
`client.Webhooks.CreateAsync` and so on. Results are `System.Text.Json.JsonElement`.

## Retries and idempotency

Calls that create or schedule send a fresh `Idempotency-Key` (pass `idempotencyKey:` to choose it).
The client retries rate limits (honouring `Retry-After`), server errors and network failures only
for reads and those keyed calls, reusing the key so the server returns the original result instead
of creating a duplicate. Failures throw `PostYapsException` with `Status`, `Message`, `Issues` and
`IdempotencyKey`.

## Uploads and webhooks

```csharp
var media = await client.UploadAsync(await File.ReadAllBytesAsync("slide.png"), "image/png", 1080, 1920);

var webhookEvent = Webhook.Verify(rawBody, request.Headers["Post-Yaps-Timestamp"], request.Headers["Post-Yaps-Signature"], secret);
```

MIT licensed. Part of [richawo/post-yaps](https://github.com/richawo/post-yaps).
