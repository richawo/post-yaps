// Runs the real CLI against a local mock of the API. Covers the paths where a
// mistake would hurt: publishing without approval, losing the key file's
// permissions, and damaging an existing MCP config.
import { afterAll, beforeAll, expect, test } from "bun:test";
import { mkdtempSync, readFileSync, statSync, writeFileSync, mkdirSync, existsSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { imageSize } from "./cli/media.js";
import { VERSION } from "./version.js";

type Seen = { method: string; path: string; body: unknown; headers: Headers };
const seen: Seen[] = [];
let server: ReturnType<typeof Bun.serve>;
const home = mkdtempSync(join(tmpdir(), "post-yaps-cli-"));

const routes: Record<string, (body: any) => unknown> = {
  "GET /v1/workspace": () => ({ workspace: { id: "ws_1", name: "Test Studio" }, key: { name: "cli", scopes: ["posts:write"] }, billing: { plan: "1k", status: "active" }, channels: [] }),
  "GET /v1/channels": () => ({ channels: [
    { id: "ch_li", provider: "linkedin", name: "Acme on LinkedIn", disabled: 0, platform: "linkedin", needsReconnect: false },
    { id: "ch_x", provider: "x", name: "acme", disabled: 0, platform: "x", needsReconnect: false },
    { id: "ch_old", provider: "x", name: "old", disabled: 1, platform: "x", needsReconnect: false },
  ] }),
  "POST /v1/media": () => ({ id: "med_1", chunkSize: 1024 }),
  "PUT /v1/media/med_1/parts/1": () => ({ ok: true }),
  "POST /v1/media/med_1/complete": () => ({ id: "med_1", state: "ready" }),
  "POST /v1/posts/quick": (body) => ({ post: { id: "post_1", revision: 1, scheduledAt: body.scheduledAt ?? null }, issues: [], nextSteps: [] }),
  "GET /v1/posts/post_1": () => ({ id: "post_1", revision: 3, state: "draft", caption: "hi" }),
  "POST /v1/posts/post_1/schedule": () => ({ kind: "scheduled", count: 1, postIds: ["post_1"] }),
};

beforeAll(() => {
  server = Bun.serve({
    port: 0,
    async fetch(request) {
      const url = new URL(request.url);
      const text = request.method === "PUT" ? "" : await request.text();
      seen.push({ method: request.method, path: url.pathname, body: text ? JSON.parse(text) : undefined, headers: request.headers });
      const route = routes[`${request.method} ${url.pathname}`];
      return route ? Response.json(route(text ? JSON.parse(text) : {}), { status: request.method === "POST" && url.pathname.endsWith("quick") ? 201 : 200 }) : Response.json({ error: "not found" }, { status: 404 });
    },
  });
});
afterAll(() => server.stop(true));

async function cli(args: string[], { stdin, key = "mill_test" }: { stdin?: string; key?: string | null } = {}) {
  const env: Record<string, string> = { PATH: process.env.PATH ?? "", HOME: home, POST_YAPS_CONFIG_DIR: join(home, "config"), POST_YAPS_BASE_URL: `http://localhost:${server.port}/v1` };
  if (key) env.POST_YAPS_API_KEY = key;
  const child = Bun.spawn(["bun", join(import.meta.dir, "cli.ts"), ...args], { env, stdin: stdin === undefined ? "ignore" : new Blob([stdin]), stdout: "pipe", stderr: "pipe" });
  const [stdout, stderr, code] = await Promise.all([new Response(child.stdout).text(), new Response(child.stderr).text(), child.exited]);
  return { stdout, stderr, code };
}

const png = (width: number, height: number) => {
  const bytes = new Uint8Array(33);
  bytes.set([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a, 0, 0, 0, 13, 0x49, 0x48, 0x44, 0x52]);
  new DataView(bytes.buffer).setUint32(16, width);
  new DataView(bytes.buffer).setUint32(20, height);
  return bytes;
};

test("draft resolves platforms to live accounts, uploads a file and never publishes", async () => {
  seen.length = 0;
  const file = join(home, "slide.png");
  writeFileSync(file, png(1080, 1920));
  const result = await cli(["draft", "Launch day", "--to", "linkedin", "--media", file, "--at", "2026-12-20T09:00:00Z"]);
  expect(result.code).toBe(0);
  expect(seen.find((r) => r.path === "/v1/media")!.body).toMatchObject({ mime: "image/png", width: 1080, height: 1920, bytes: 33 });
  const quick = seen.find((r) => r.path === "/v1/posts/quick")!;
  expect(quick.body).toEqual({ caption: "Launch day", channelIds: ["ch_li"], mediaIds: ["med_1"], scheduledAt: "2026-12-20T09:00:00Z" });
  expect(quick.headers.get("idempotency-key")).toBeTruthy();
  expect(quick.headers.get("user-agent")).toBe(`post-yaps-cli/${VERSION}`);
  expect(seen.some((r) => r.path.includes("schedule") || r.path.includes("queue"))).toBe(false);
});

test("--to x skips disconnected accounts, and an unknown target fails before anything is created", async () => {
  seen.length = 0;
  await cli(["draft", "hi", "--to", "x"]);
  expect((seen.find((r) => r.path === "/v1/posts/quick")!.body as { channelIds: string[] }).channelIds).toEqual(["ch_x"]);
  seen.length = 0;
  const result = await cli(["draft", "hi", "--to", "tiktok"]);
  expect(result.code).toBe(2);
  expect(seen.some((r) => r.path === "/v1/posts/quick")).toBe(false);
});

test("schedule refuses without --yes when nobody can confirm, and sends the current revision with it", async () => {
  seen.length = 0;
  const refused = await cli(["schedule", "post_1"]);
  expect(refused.code).toBe(2);
  expect(refused.stderr).toContain("--yes");
  expect(seen.some((r) => r.path.endsWith("/schedule"))).toBe(false);

  const approved = await cli(["schedule", "post_1", "--yes"]);
  expect(approved.code).toBe(0);
  const call = seen.find((r) => r.path.endsWith("/schedule"))!;
  expect(call.body).toEqual({ revision: 3 });
  expect(call.headers.get("idempotency-key")).toBeTruthy();
});

test("login verifies the key, saves it readable only by the owner and never prints it", async () => {
  const result = await cli(["login"], { stdin: "mill_secret_from_stdin\n", key: null });
  expect(result.code).toBe(0);
  expect(result.stdout + result.stderr).not.toContain("mill_secret_from_stdin");
  const path = join(home, "config", "config.json");
  expect(JSON.parse(readFileSync(path, "utf8")).apiKey).toBe("mill_secret_from_stdin");
  if (process.platform !== "win32") expect(statSync(path).mode & 0o777).toBe(0o600);
  expect(seen.at(-1)!.headers.get("authorization")).toBe("Bearer mill_secret_from_stdin");
});

test("setup keeps existing MCP servers, backs the file up, and leaves unparseable files alone", async () => {
  mkdirSync(join(home, ".cursor"), { recursive: true });
  const cursor = join(home, ".cursor", "mcp.json");
  writeFileSync(cursor, JSON.stringify({ mcpServers: { other: { url: "https://example.com/mcp" } } }));
  const added = await cli(["setup", "cursor"]);
  expect(added.code).toBe(0);
  expect(JSON.parse(readFileSync(cursor, "utf8")).mcpServers).toEqual({ other: { url: "https://example.com/mcp" }, "post-yaps": { url: "https://post.yaps.ai/mcp" } });
  expect(existsSync(`${cursor}.bak`)).toBe(true);
  expect((await cli(["setup", "cursor"])).stdout).toContain("already");

  mkdirSync(join(home, ".codeium", "windsurf"), { recursive: true });
  const windsurf = join(home, ".codeium", "windsurf", "mcp_config.json");
  writeFileSync(windsurf, "{ // comment\n}");
  const refused = await cli(["setup", "windsurf"]);
  expect(refused.code).toBe(1);
  expect(readFileSync(windsurf, "utf8")).toBe("{ // comment\n}");
});

test("reads image sizes from JPEG and WebP headers", () => {
  const jpeg = new Uint8Array([0xff, 0xd8, 0xff, 0xe0, 0, 4, 0, 0, 0xff, 0xc0, 0, 17, 8, 0x07, 0x80, 0x04, 0x38, 3]);
  expect(imageSize(jpeg)).toEqual({ mime: "image/jpeg", width: 1080, height: 1920 });
  const webp = new Uint8Array(30);
  webp.set([...new TextEncoder().encode("RIFF"), 0, 0, 0, 0, ...new TextEncoder().encode("WEBPVP8X")]);
  webp.set([(1080 - 1) & 0xff, (1080 - 1) >> 8, 0, (1920 - 1) & 0xff, (1920 - 1) >> 8, 0], 24);
  expect(imageSize(webp)).toEqual({ mime: "image/webp", width: 1080, height: 1920 });
});

test("the compiled-in version matches package.json", () => {
  expect(VERSION).toBe(JSON.parse(readFileSync(join(import.meta.dir, "..", "package.json"), "utf8")).version);
});
