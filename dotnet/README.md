# Post Yaps for .NET

The official .NET client for the [Post Yaps API](https://post.yaps.ai/docs/): draft, schedule and
publish social posts to LinkedIn, X, TikTok, Instagram, Pinterest, YouTube and more. .NET 8+, no
dependencies.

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
