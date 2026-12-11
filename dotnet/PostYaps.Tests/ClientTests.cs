using System;
using System.Collections.Generic;
using System.Linq;
using System.Net;
using System.Net.Http;
using System.Text;
using System.Threading;
using System.Threading.Tasks;
using PostYaps;
using Xunit;

public class ClientTests
{
    private sealed record Seen(string Method, string Url, string? Key, string? Auth, string Body);

    private sealed class Scripted(Queue<HttpResponseMessage> responses) : HttpMessageHandler
    {
        public List<Seen> Requests { get; } = new();

        protected override async Task<HttpResponseMessage> SendAsync(HttpRequestMessage request, CancellationToken cancellationToken)
        {
            var body = request.Content is null ? "" : await request.Content.ReadAsStringAsync(cancellationToken);
            Requests.Add(new Seen(request.Method.Method, request.RequestUri!.AbsoluteUri,
                request.Headers.TryGetValues("Idempotency-Key", out var keys) ? keys.Single() : null,
                request.Headers.Authorization?.ToString(), body));
            return responses.Dequeue();
        }
    }

    private static HttpResponseMessage Response(int status, string body, string? retryAfter = null)
    {
        var response = new HttpResponseMessage((HttpStatusCode)status) { Content = new StringContent(body, Encoding.UTF8, "application/json") };
        if (retryAfter is not null) response.Headers.TryAddWithoutValidation("Retry-After", retryAfter);
        return response;
    }

    private static (PostYapsClient, Scripted) Client(params HttpResponseMessage[] responses)
    {
        var handler = new Scripted(new Queue<HttpResponseMessage>(responses));
        return (new PostYapsClient("mill_test", "https://api.invalid/v1", new HttpClient(handler), maxRetryDelay: TimeSpan.FromMilliseconds(50)), handler);
    }

    [Fact]
    public async Task KeyedWriteReusesItsKeyWhenRetryingARateLimit()
    {
        var (client, handler) = Client(Response(429, """{"error":"slow down"}""", "0"), Response(201, """{"post":{"id":"p1","revision":1},"issues":[]}"""));
        var draft = await client.Posts.QuickAsync(new { caption = "hi", channelIds = new[] { "c1" } });
        Assert.Equal("p1", draft.GetProperty("post").GetProperty("id").GetString());
        Assert.Equal(2, handler.Requests.Count);
        Assert.NotNull(handler.Requests[0].Key);
        Assert.Equal(handler.Requests[0].Key, handler.Requests[1].Key);
        Assert.Equal("https://api.invalid/v1/posts/quick", handler.Requests[0].Url);
        Assert.Equal("Bearer mill_test", handler.Requests[0].Auth);
        Assert.Equal("""{"caption":"hi","channelIds":["c1"]}""", handler.Requests[0].Body);
    }

    [Fact]
    public async Task UnkeyedWriteIsNotRetriedAndErrorsCarryDetails()
    {
        var (client, handler) = Client(Response(503, """{"error":"try later","issues":[{"code":"x"}]}"""));
        var error = await Assert.ThrowsAsync<PostYapsException>(() => client.Captions.AssistAsync(new { prompt = "hi" }));
        Assert.Equal((503, "try later", 1), (error.Status, error.Message, error.Issues.Count));
        Assert.Single(handler.Requests);
    }

    [Fact]
    public async Task PathAndQueryEncoding()
    {
        var (client, handler) = Client(Response(200, "{}"), Response(200, "{}"));
        await client.Setup.ConnectLinkAsync(new { platforms = new[] { "tiktok", "x" } });
        await client.Posts.GetAsync("a/b");
        Assert.Equal("https://api.invalid/v1/setup/connect?platforms=tiktok%2Cx", handler.Requests[0].Url);
        Assert.Equal("https://api.invalid/v1/posts/a%2Fb", handler.Requests[1].Url);
    }

    [Fact]
    public void VerifiesWebhooks()
    {
        var body = Encoding.UTF8.GetBytes("""{"type":"webhook.test","createdAt":"2026-12-11T00:00:00Z","data":{"message":"hello"}}""");
        const string signature = "v1=a804b8c725d5918c2e00a97db149de56db6c72cb407d4e383c5bf14b638f5d88";
        var webhookEvent = Webhook.Verify(body, "1765411200", signature, "whsec_test_secret", now: 1765411210);
        Assert.Equal("hello", webhookEvent.GetProperty("data").GetProperty("message").GetString());
        Assert.Throws<WebhookVerificationException>(() => Webhook.Verify(body.Append((byte)' ').ToArray(), "1765411200", signature, "whsec_test_secret", now: 1765411210));
        Assert.Throws<WebhookVerificationException>(() => Webhook.Verify(body, "1765411200", signature, "whsec_test_secret", now: 1765411200 + 3600));
    }
}
