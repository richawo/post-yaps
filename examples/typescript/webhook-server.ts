/**
 * Receive Post Yaps webhooks in Node.js: know when a social post is published or fails.
 *
 * A small HTTP server that checks each webhook's signature, then logs the live post URL
 * for delivery.published and the reason for delivery.failed. Create the webhook in Post
 * Yaps (Settings, Automation access, Webhooks, or POST /webhooks) and copy its whsec_ secret.
 *
 *   POST_YAPS_WEBHOOK_SECRET=whsec_... npx tsx webhook-server.ts
 *
 * Webhook events and retries: https://post.yaps.ai/docs/webhooks/
 */
import { createServer } from "node:http";
import { verifyWebhook, WebhookVerificationError } from "post-yaps";

const secret = process.env.POST_YAPS_WEBHOOK_SECRET;
if (!secret) throw new Error("Set POST_YAPS_WEBHOOK_SECRET to the webhook's whsec_ secret.");
const port = Number(process.env.PORT ?? 3000);
const seen = new Set<string>(); // use a database in production: delivery is at least once

createServer(async (request, response) => {
  const chunks: Buffer[] = [];
  for await (const chunk of request) chunks.push(chunk as Buffer);
  try {
    // Verify the raw body exactly as received, before parsing it.
    const event = await verifyWebhook(new Uint8Array(Buffer.concat(chunks)), request.headers, secret);
    const deliveryHeader = request.headers["post-yaps-delivery"];
    const id = Array.isArray(deliveryHeader) ? deliveryHeader[0] : deliveryHeader;
    if (id && seen.has(id)) return void response.writeHead(204).end();
    if (id) seen.add(id);

    if (event.type === "delivery.published") console.log(`Published on ${event.data.provider}: ${event.data.remoteUrl}`);
    else if (event.type === "delivery.failed") console.log(`Failed on ${event.data.provider}: ${event.data.message}`);
    else console.log(`Received ${event.type}`);
    response.writeHead(204).end();
  } catch (error) {
    if (!(error instanceof WebhookVerificationError)) throw error;
    response.writeHead(401).end();
  }
}).listen(port, () => console.log(`Listening for Post Yaps webhooks on http://localhost:${port}`));
