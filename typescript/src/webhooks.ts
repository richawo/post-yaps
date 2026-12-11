// Webhook payloads as the Worker writes them (cloudflare/scheduler/src/webhooks.ts)
// and the docs describe them (/docs/webhooks/).
interface Envelope<Type extends string, Data> {
  type: Type;
  /** ISO 8601 time of the change. */
  createdAt: string;
  data: Data;
}
export type DeliveryWebhookEvent = Envelope<
  "delivery.published" | "delivery.inbox" | "delivery.failed" | "delivery.needs_review",
  { deliveryId: string; postId: string; channelId: string; provider: string; account: string; state: string; scheduledAt: string; remoteUrl: string | null; message: string | null; title: string | null }
>;
export type AccountWebhookEvent = Envelope<"account.connected" | "account.disconnected", { channelId: string; provider: string; account: string }>;
export type TestWebhookEvent = Envelope<"webhook.test", { message: string }>;
export type WebhookEvent = DeliveryWebhookEvent | AccountWebhookEvent | TestWebhookEvent;

export class WebhookVerificationError extends Error {
  constructor(message: string) {
    super(message);
    this.name = "WebhookVerificationError";
  }
}

type HeaderSource = Headers | Record<string, string | string[] | undefined>;
function header(headers: HeaderSource, name: string): string {
  if (typeof (headers as Headers).get === "function") return (headers as Headers).get(name) ?? "";
  const entry = Object.entries(headers).find(([key]) => key.toLowerCase() === name)?.[1];
  return (Array.isArray(entry) ? entry[0] : entry) ?? "";
}

/**
 * Checks Post-Yaps-Signature (`v1=` + hex HMAC-SHA256 of `<timestamp>.<raw body>`,
 * keyed with the whole whsec_ secret) and the timestamp, then returns the parsed
 * event. Pass the raw body exactly as received, before any JSON parsing.
 * Deduplicate on the Post-Yaps-Delivery header: delivery is at least once.
 */
export async function verifyWebhook(rawBody: string | Uint8Array, headers: HeaderSource, secret: string, options: { toleranceSeconds?: number; now?: number } = {}): Promise<WebhookEvent> {
  const timestamp = header(headers, "post-yaps-timestamp");
  const signature = header(headers, "post-yaps-signature");
  const tolerance = options.toleranceSeconds ?? 300;
  const now = (options.now ?? Date.now()) / 1000;
  if (!/^\d+$/.test(timestamp)) throw new WebhookVerificationError("Missing or invalid Post-Yaps-Timestamp header.");
  if (Math.abs(now - Number(timestamp)) > tolerance) throw new WebhookVerificationError("The webhook timestamp is outside the allowed tolerance.");
  const body = typeof rawBody === "string" ? new TextEncoder().encode(rawBody) : rawBody;
  const signed = new Uint8Array([...new TextEncoder().encode(`${timestamp}.`), ...body]);
  const key = await crypto.subtle.importKey("raw", new TextEncoder().encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const expected = "v1=" + [...new Uint8Array(await crypto.subtle.sign("HMAC", key, signed))].map((byte) => byte.toString(16).padStart(2, "0")).join("");
  // Constant-time comparison over equal-length strings.
  let difference = signature.length ^ expected.length;
  for (let i = 0; i < expected.length; i++) difference |= (signature.charCodeAt(i) || 0) ^ expected.charCodeAt(i);
  if (difference !== 0) throw new WebhookVerificationError("The webhook signature does not match.");
  return JSON.parse(new TextDecoder().decode(body)) as WebhookEvent;
}
