// Runs every example, in TypeScript and Python, against a local stand-in for the Post Yaps
// API. Each request body is checked against the request schema in openapi.json, and each
// platform setting against the keys and values the platforms docs list. Nothing reaches
// post.yaps.ai. Status codes follow the contract (201 for creates). Run from the repository
// root: bun examples/test/run.ts
import { createHmac } from "node:crypto";
import { readFileSync } from "node:fs";

type Schema = Record<string, any>;
const root = new URL("../../", import.meta.url).pathname;
const contract = JSON.parse(readFileSync(`${root}openapi.json`, "utf8"));
const ids = { tiktok: "", instagram: "", linkedin: "", x: "", youtube: "", pinterest: "", bluesky: "" } as Record<string, string>;
for (const [index, provider] of Object.keys(ids).entries()) ids[provider] = `00000000-0000-4000-8000-00000000000${index}`;

// From https://post.yaps.ai/docs/platforms/ (settings each live platform accepts).
const settingRules: Record<string, Record<string, (value: unknown) => boolean>> = {
  tiktok: {
    content_posting_method: (v) => v === "DIRECT_POST" || v === "UPLOAD",
    privacy_level: (v) => ["PUBLIC_TO_EVERYONE", "MUTUAL_FOLLOW_FRIENDS", "FOLLOWER_OF_CREATOR", "SELF_ONLY"].includes(v as string),
    musicConsent: (v) => typeof v === "boolean",
  },
  instagram: { post_type: (v) => v === "post" || v === "story" },
  linkedin: {},
  x: { thread: (v) => typeof v === "boolean", who_can_reply_post: (v) => ["everyone", "following", "mentionedUsers"].includes(v as string) },
  youtube: {
    title: (v) => typeof v === "string" && v.length >= 2 && v.length <= 100,
    type: (v) => ["private", "unlisted", "public"].includes(v as string),
    selfDeclaredMadeForKids: (v) => v === "yes" || v === "no",
    tags: (v) => Array.isArray(v) && v.every((tag) => typeof tag === "string"),
  },
  pinterest: { boardId: (v) => typeof v === "string", title: (v) => typeof v === "string", link: (v) => typeof v === "string", altText: (v) => typeof v === "string" },
  bluesky: { altTexts: (v) => typeof v === "object" && v !== null && Object.values(v).every((text) => typeof text === "string") },
};

function check(schema: Schema, value: unknown, path: string): string[] {
  if (schema.anyOf) return schema.anyOf.some((option: Schema) => check(option, value, path).length === 0) ? [] : [`${path}: matches no allowed shape`];
  const type = Array.isArray(value) ? "array" : value === null ? "null" : typeof value === "number" && Number.isInteger(value) ? "integer" : typeof value;
  if (schema.type && schema.type !== type && !(schema.type === "number" && type === "integer")) return [`${path}: expected ${schema.type}, got ${type}`];
  const errors: string[] = [];
  if (type === "string" && schema.pattern && !new RegExp(schema.pattern).test(value as string)) errors.push(`${path}: does not match ${schema.pattern}`);
  if (type === "string" && schema.maxLength && (value as string).length > schema.maxLength) errors.push(`${path}: too long`);
  if (type === "array") {
    const items = value as unknown[];
    if (schema.minItems && items.length < schema.minItems) errors.push(`${path}: fewer than ${schema.minItems} items`);
    if (schema.maxItems && items.length > schema.maxItems) errors.push(`${path}: more than ${schema.maxItems} items`);
    items.forEach((item, index) => errors.push(...check(schema.items ?? {}, item, `${path}[${index}]`)));
  }
  if (type === "object" && schema.properties) {
    const object = value as Record<string, unknown>;
    for (const key of schema.required ?? []) if (!(key in object)) errors.push(`${path}.${key}: missing`);
    for (const [key, entry] of Object.entries(object)) {
      if (schema.properties[key]) errors.push(...check(schema.properties[key], entry, `${path}.${key}`));
      else if (schema.additionalProperties === false) errors.push(`${path}.${key}: not in the contract`);
    }
  }
  return errors;
}

function requestSchema(method: string, path: string): Schema | undefined {
  for (const [template, operations] of Object.entries<any>(contract.paths)) {
    const pattern = new RegExp(`^${template.replace(/\{[^}]+\}/g, "[^/]+")}$`);
    if (pattern.test(path)) return operations[method.toLowerCase()]?.requestBody?.content?.["application/json"]?.schema;
  }
}

let requests: { method: string; path: string; body: any }[] = [];
const problems: string[] = [];
const now = Date.now();
let mediaCount = 0;

const server = Bun.serve({
  port: 0,
  async fetch(request) {
    const url = new URL(request.url);
    const path = url.pathname.replace(/^\/api\/v1/, "");
    const body = request.method === "GET" ? undefined : await request.json();
    requests.push({ method: request.method, path, body });
    if (request.headers.get("authorization") !== "Bearer test_key") problems.push(`${path}: missing bearer key`);
    const schema = requestSchema(request.method, path);
    if (body !== undefined) {
      if (!schema) problems.push(`${request.method} ${path}: no such operation in openapi.json`);
      else problems.push(...check(schema, body, `${request.method} ${path}`));
    }
    if (path === "/posts/quick") {
      for (const override of body.overrides ?? []) {
        const provider = Object.keys(ids).find((key) => ids[key] === override.channelId)!;
        for (const [key, value] of Object.entries(override.settings ?? {})) {
          const rule = settingRules[provider]?.[key];
          if (!rule) problems.push(`${provider} setting ${key}: not a documented setting`);
          else if (!rule(value)) problems.push(`${provider} setting ${key}: invalid value ${JSON.stringify(value)}`);
        }
      }
    }

    if (path === "/channels") {
      return Response.json({ channels: Object.entries(ids).map(([provider, id]) => ({ id, provider, name: `Test ${provider}`, disabled: 0, platform: provider, needsReconnect: false })) });
    }
    if (path === "/media/from-url") {
      const id = `11111111-1111-4111-8111-${String(++mediaCount).padStart(12, "0")}`;
      return Response.json({ id, name: "image.jpg", mime: "image/jpeg", bytes: 1000, kind: "image", width: 1080, height: 1920, state: "ready", createdAt: now, next: "Attach this media id to a draft." }, { status: 201 });
    }
    if (/^\/channels\/[^/]+\/pinterest-boards$/.test(path)) return Response.json({ items: [{ id: "123456789", name: "Desk ideas" }], bookmark: null, sandbox: false });
    if (path === "/posts/quick") {
      const post = { id: "22222222-2222-4222-8222-222222222222", revision: 1, state: "draft", title: "", caption: body.caption, mediaIds: body.mediaIds ?? [], targets: [], timezone: "UTC", scheduledAt: body.scheduledAt ?? null, createdAt: now, updatedAt: now };
      const issues = body.channelIds.length > 1 ? [{ channelId: ids.youtube, message: "Choose the YouTube visibility." }] : [];
      return Response.json({ post, issues, nextSteps: [] }, { status: 201 });
    }
    if (/^\/posts\/[^/]+\/schedule$/.test(path)) return Response.json({ kind: "schedule", count: 1, postIds: [path.split("/")[2]] }, { status: 201 });
    return Response.json({ error: `Not handled by the test server: ${request.method} ${path}` }, { status: 404 });
  },
});

// Start Python from the project's environment directly: killing a `uv run` wrapper can leave
// its Python child running, which kept the webhook server's pipe open and hung CI.
const sync = Bun.spawnSync(["uv", "sync", "--quiet", "--project", `${root}python`]);
if (sync.exitCode !== 0) throw new Error(`uv sync failed: ${sync.stderr.toString()}`);
const python = `${root}python/.venv/bin/python`;

const env = { ...process.env, POST_YAPS_API_KEY: "test_key", POST_YAPS_BASE_URL: `http://localhost:${server.port}/api/v1` };
const image = "https://example.com/1.jpg";
const cases: { name: string; args: string[]; expect: string[] }[] = [
  { name: "tiktok-carousel", args: [image, "https://example.com/2.jpg", "--caption", "Study habits", "--schedule"], expect: ["GET /channels", "POST /media/from-url", "POST /media/from-url", "POST /posts/quick", "POST /posts/22222222-2222-4222-8222-222222222222/schedule"] },
  { name: "tiktok-carousel", args: [image, "--privacy", "SELF_ONLY", "--music-consent"], expect: ["GET /channels", "POST /media/from-url", "POST /posts/quick"] },
  { name: "instagram-carousel", args: [image, "https://example.com/2.jpg", "--caption", "Swipe", "--schedule"], expect: ["GET /channels", "POST /media/from-url", "POST /media/from-url", "POST /posts/quick", "POST /posts/22222222-2222-4222-8222-222222222222/schedule"] },
  { name: "linkedin-post", args: ["--caption", "Dark mode", "--image", image, "--at", "2026-12-20T09:00:00Z", "--schedule"], expect: ["GET /channels", "POST /media/from-url", "POST /posts/quick", "POST /posts/22222222-2222-4222-8222-222222222222/schedule"] },
  { name: "x-post", args: ["--caption", "A long thread", "--thread", "--replies", "following"], expect: ["GET /channels", "POST /posts/quick"] },
  { name: "youtube-short", args: ["https://example.com/short.mp4", "--title", "Dark mode", "--visibility", "unlisted", "--made-for-kids", "no", "--tag", "shorts"], expect: ["GET /channels", "POST /media/from-url", "POST /posts/quick"] },
  { name: "pinterest-pin", args: [image], expect: ["GET /channels", "GET /channels/00000000-0000-4000-8000-000000000005/pinterest-boards"] },
  { name: "pinterest-pin", args: [image, "--board", "123456789", "--title", "Desks", "--link", "https://example.com", "--alt", "A desk"], expect: ["GET /channels", "POST /media/from-url", "POST /posts/quick"] },
  { name: "bluesky-post", args: ["--caption", "New desk", "--image", image, "--alt", "A desk"], expect: ["GET /channels", "POST /media/from-url", "POST /posts/quick"] },
  { name: "cross-post", args: ["--caption", "We shipped dark mode.", "--short", "Dark mode.", "--image", image, "--schedule"], expect: ["GET /channels", "POST /media/from-url", "POST /posts/quick"] },
];

let failed = 0;
for (const language of ["typescript", "python"] as const) {
  for (const testCase of cases) {
    requests = [];
    const before = problems.length;
    const command = language === "typescript"
      ? ["bun", `${root}examples/typescript/${testCase.name}.ts`, ...testCase.args]
      : [python, `${root}examples/python/${testCase.name.replaceAll("-", "_")}.py`, ...testCase.args];
    const run = Bun.spawnSync(command, { env, cwd: `${root}examples/${language}`, timeout: 60_000 });
    const seen = requests.map((request) => `${request.method} ${request.path}`);
    const ok = run.exitCode === 0 && problems.length === before && JSON.stringify(seen) === JSON.stringify(testCase.expect);
    console.log(`${ok ? "ok  " : "FAIL"} ${language} ${testCase.name} ${testCase.args.join(" ")}`);
    if (!ok) {
      failed++;
      console.log(`  exit ${run.exitCode}\n  requests: ${seen.join(", ")}\n  expected: ${testCase.expect.join(", ")}`);
      for (const problem of problems.slice(before)) console.log(`  ${problem}`);
      console.log(run.stderr.toString().trim().split("\n").slice(-6).map((line) => `  ${line}`).join("\n"));
    }
  }
}

// Webhook servers: a signed event is accepted, a tampered one gets 401.
const secret = "whsec_test_secret";
for (const language of ["typescript", "python"] as const) {
  const port = String(40000 + Math.floor(Math.random() * 20000));
  const command = language === "typescript"
    ? ["bun", `${root}examples/typescript/webhook-server.ts`]
    : [python, `${root}examples/python/webhook_server.py`];
  const child = Bun.spawn(command, { env: { ...env, POST_YAPS_WEBHOOK_SECRET: secret, PORT: port }, cwd: `${root}examples/${language}`, stdout: "pipe", stderr: "pipe" });
  const body = JSON.stringify({ type: "delivery.published", createdAt: new Date().toISOString(), data: { provider: "linkedin", remoteUrl: "https://www.linkedin.com/feed/update/1" } });
  const timestamp = String(Math.floor(Date.now() / 1000));
  const signature = "v1=" + createHmac("sha256", secret).update(`${timestamp}.${body}`).digest("hex");
  const send = (sig: string) => fetch(`http://localhost:${port}/`, { method: "POST", body, headers: { "content-type": "application/json", "post-yaps-timestamp": timestamp, "post-yaps-signature": sig, "post-yaps-delivery": "d1" } }).then((response) => response.status).catch(() => 0);
  let accepted = 0;
  for (let attempt = 0; attempt < 150 && accepted === 0; attempt++) {
    accepted = await send(signature);
    if (accepted === 0) await Bun.sleep(200);
  }
  const rejected = await send(signature.replace(/.$/, (c) => (c === "0" ? "1" : "0")));
  child.kill("SIGKILL");
  await child.exited;
  const output = await Promise.race([new Response(child.stdout).text(), Bun.sleep(5_000).then(() => "(no output within 5 s)")]);
  const ok = accepted === 204 && rejected === 401 && output.includes("Published on linkedin: https://www.linkedin.com/feed/update/1");
  console.log(`${ok ? "ok  " : "FAIL"} ${language} webhook-server`);
  if (!ok) {
    failed++;
    const errors = await Promise.race([new Response(child.stderr).text(), Bun.sleep(5_000).then(() => "")]);
    console.log(`  signed: ${accepted}, tampered: ${rejected}\n  ${output.trim()}\n  ${errors.trim()}`);
  }
}

server.stop(true);
if (failed) {
  console.log(`${failed} example run(s) failed.`);
  process.exit(1);
}
console.log("Every example ran against the API contract.");
