import { expect, test } from "bun:test";
import { PostYaps, PostYapsError, verifyWebhook, WebhookVerificationError, type QuickPostResult } from "./index.js";

// A fake API that records each request and answers from a queue.
function fakeApi(responses: Array<() => Response>) {
  const requests: Request[] = [];
  const fetch = (async (input: Request) => {
    requests.push(input);
    return responses.shift()!();
  }) as unknown as typeof globalThis.fetch;
  return { requests, client: new PostYaps({ apiKey: "mill_test", baseUrl: "https://api.invalid/v1", fetch, maxRetryDelayMs: 50 }) };
}
const json = (body: unknown, status = 200, headers: Record<string, string> = {}) => () => Response.json(body, { status, headers });

test("keyed writes send one Idempotency-Key and reuse it when retrying a rate limit", async () => {
  const result = { post: { id: "p" }, issues: [], nextSteps: [] };
  const { requests, client } = fakeApi([json({ error: "Slow down." }, 429, { "Retry-After": "0" }), json(result, 201)]);
  const created: QuickPostResult = await client.posts.quick({ caption: "Hello", channelIds: ["c"] });
  expect(created).toEqual(result as unknown as QuickPostResult);
  expect(requests).toHaveLength(2);
  const [first, second] = requests.map((request) => request.headers.get("idempotency-key"));
  expect(first).toMatch(/^[0-9a-f-]{36}$/);
  expect(second).toBe(first!);
  expect(requests[0]!.headers.get("authorization")).toBe("Bearer mill_test");
  expect(requests[0]!.url).toBe("https://api.invalid/v1/posts/quick");
});

test("unkeyed writes are never retried, and failures carry status, issues and the key", async () => {
  const assist = fakeApi([json({ error: "Try again later." }, 503), json({}, 200)]);
  await expect(assist.client.captions.assist({ mode: "draft", brief: "Launch" } as never)).rejects.toMatchObject({ status: 503, message: "Try again later." });
  expect(assist.requests).toHaveLength(1);

  const issues = [{ channelId: "", message: "Request owner review and get this saved revision approved before scheduling." }];
  const schedule = fakeApi([json({ error: "Resolve the checks.", issues }, 422)]);
  const failure = await schedule.client.posts.schedule("p", { revision: 2 }, { idempotencyKey: "11111111-1111-4111-8111-111111111111" }).catch((error) => error);
  expect(failure).toBeInstanceOf(PostYapsError);
  expect(failure).toMatchObject({ status: 422, issues, idempotencyKey: "11111111-1111-4111-8111-111111111111" });
});

test("verifyWebhook accepts the server's signature and rejects tampering and stale timestamps", async () => {
  const secret = "whsec_test", body = JSON.stringify({ type: "webhook.test", createdAt: "2026-10-23T10:00:00.000Z", data: { message: "hi" } }), timestamp = "1792750000";
  // Signed the same way as cloudflare/scheduler/src/webhooks.ts.
  const key = await crypto.subtle.importKey("raw", new TextEncoder().encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const mac = [...new Uint8Array(await crypto.subtle.sign("HMAC", key, new TextEncoder().encode(`${timestamp}.${body}`)))].map((b) => b.toString(16).padStart(2, "0")).join("");
  const headers = new Headers({ "Post-Yaps-Timestamp": timestamp, "Post-Yaps-Signature": `v1=${mac}` });
  const now = Number(timestamp) * 1000;
  expect(await verifyWebhook(body, headers, secret, { now })).toMatchObject({ type: "webhook.test", data: { message: "hi" } });
  expect(await verifyWebhook(body, { "post-yaps-timestamp": timestamp, "post-yaps-signature": `v1=${mac}` }, secret, { now })).toMatchObject({ type: "webhook.test" });
  await expect(verifyWebhook(body.replace("hi", "hey"), headers, secret, { now })).rejects.toBeInstanceOf(WebhookVerificationError);
  await expect(verifyWebhook(body, headers, "whsec_other", { now })).rejects.toBeInstanceOf(WebhookVerificationError);
  await expect(verifyWebhook(body, headers, secret, { now: now + 301_000 })).rejects.toThrow("tolerance");
});
