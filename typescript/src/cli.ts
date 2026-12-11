#!/usr/bin/env node
// The post-yaps command-line tool. Human-readable output by default; --json
// prints the API response unchanged for scripts and agents.
import { existsSync, readFileSync } from "node:fs";
import { basename } from "node:path";
import { createInterface } from "node:readline";
import { parseArgs } from "node:util";
import { PostYaps, PostYapsError, DEFAULT_BASE_URL, type Channel } from "./index.js";
import { clearConfig, configPath, readConfig, resolveBaseUrl, resolveKey, writeConfig } from "./cli/config.js";
import { imageSize, mimeFromName } from "./cli/media.js";
import { CLIENTS, MCP_URL, runSetup } from "./cli/setup.js";
import { VERSION } from "./version.js";

const HELP = `post-yaps ${VERSION}: draft, schedule and publish social posts from the terminal or an AI agent.

Set up
  setup [client...]        Add the Post Yaps MCP server to your AI tools (${CLIENTS.map((c) => c.id).join(", ")}, or all)
                           With no client, configures every one found. --dry-run shows what would change.
  login                    Save an automation key (paste it when asked, or pipe it in)
  logout                   Forget the saved key
  whoami                   Workspace, plan and what this key may do

Posts
  accounts                 Connected social accounts
  draft <caption>          Create a draft. --to <account|platform|all> (repeatable), --media <file|url|media id> (repeatable),
                           --at <ISO time> saves a planned time, --title, --timezone. Never publishes.
  posts                    Recent posts and deliveries. --status <scheduled|published|failed|...>, --limit <n>
  post <id>                One post
  schedule <id> --yes      Publish a draft at its saved time to real accounts
  queue <id> --yes         Publish a draft at the next free slot of a rhythm (--rhythm <id>)
  upload <file>            Upload an image (JPEG, PNG, WebP) or an MP4 (--width, --height, --duration)
  forecast                 This month's posts against your plan

Anything else
  api <METHOD> <path>      Call any endpoint, e.g. api GET /workspace. --data '<json>' or --data @file.json

Options
  --json                   Print the raw JSON response
  -h, --help               This help
  -v, --version            Version

Keys: POST_YAPS_API_KEY wins over the saved key. Create one in Post Yaps under Settings, Automation access.
MCP server: ${MCP_URL}   Docs: https://post.yaps.ai/docs/
`;

const options = {
  json: { type: "boolean" },
  help: { type: "boolean", short: "h" },
  version: { type: "boolean", short: "v" },
  yes: { type: "boolean", short: "y" },
  "dry-run": { type: "boolean" },
  to: { type: "string", multiple: true },
  media: { type: "string", multiple: true },
  at: { type: "string" },
  title: { type: "string" },
  timezone: { type: "string" },
  revision: { type: "string" },
  rhythm: { type: "string" },
  status: { type: "string" },
  limit: { type: "string" },
  data: { type: "string" },
  width: { type: "string" },
  height: { type: "string" },
  duration: { type: "string" },
  name: { type: "string" },
} as const;

type Flags = ReturnType<typeof parse>["values"];
const parse = (args: string[]) => parseArgs({ args, options, allowPositionals: true, strict: true });

class UsageError extends Error {}

const out = (text: string) => process.stdout.write(text + "\n");
const err = (text: string) => process.stderr.write(text + "\n");
const json = (value: unknown) => out(JSON.stringify(value, null, 2));

function client(): PostYaps {
  const { key } = resolveKey();
  if (!key) throw new UsageError("No key yet. Run `post-yaps login`, or set POST_YAPS_API_KEY. Create a key in Post Yaps under Settings, Automation access.");
  const userAgent = `post-yaps-cli/${VERSION}`;
  const tagged = ((input: RequestInfo | URL, init?: RequestInit) => {
    const request = new Request(input, init);
    request.headers.set("user-agent", userAgent);
    return fetch(request);
  }) as typeof fetch;
  return new PostYaps({ apiKey: key, baseUrl: resolveBaseUrl(), fetch: tagged });
}

async function readSecret(prompt: string): Promise<string> {
  if (!process.stdin.isTTY) {
    const chunks: Buffer[] = [];
    for await (const chunk of process.stdin) chunks.push(chunk as Buffer);
    return Buffer.concat(chunks).toString("utf8").trim();
  }
  const rl = createInterface({ input: process.stdin, output: process.stdout, terminal: true });
  const muted = rl as unknown as { _writeToOutput: (text: string) => void };
  process.stdout.write(prompt);
  muted._writeToOutput = () => {};
  const answer = await new Promise<string>((resolve) => rl.question("", resolve));
  rl.close();
  process.stdout.write("\n");
  return answer.trim();
}

async function confirm(question: string): Promise<boolean> {
  if (!process.stdin.isTTY) return false;
  const rl = createInterface({ input: process.stdin, output: process.stdout });
  const answer = await new Promise<string>((resolve) => rl.question(`${question} Type yes to continue: `, resolve));
  rl.close();
  return answer.trim().toLowerCase() === "yes";
}

const when = (value: unknown) => {
  if (value === null || value === undefined || value === "") return "unscheduled";
  const date = new Date(typeof value === "number" ? value : String(value));
  return Number.isNaN(date.getTime()) ? String(value) : date.toISOString().replace(".000Z", "Z");
};
const clip = (text: unknown, length = 60) => {
  const line = String(text ?? "").replace(/\s+/g, " ").trim();
  return line.length > length ? line.slice(0, length - 1) + "…" : line;
};
const table = (rows: string[][]) => {
  if (!rows.length) return;
  const widths = rows[0]!.map((_, column) => Math.max(...rows.map((row) => (row[column] ?? "").length)));
  for (const row of rows) out(row.map((cell, column) => (column === row.length - 1 ? cell : cell.padEnd(widths[column]!))).join("  "));
};

function printIssues(issues: { message?: string; code?: string }[] | undefined) {
  for (const issue of issues ?? []) out(`  ! ${issue.message ?? issue.code ?? JSON.stringify(issue)}`);
}

async function revisionOf(api: PostYaps, id: string, flags: Flags): Promise<number> {
  if (flags.revision) return Number(flags.revision);
  const post = (await api.posts.get(id)) as { revision: number };
  return post.revision;
}

async function requireApproval(flags: Flags, what: string) {
  if (flags.yes) return;
  if (await confirm(`${what} publishes to real social accounts.`)) return;
  throw new UsageError(`${what} publishes to real accounts. Pass --yes once the account owner has approved it.`);
}

async function uploadFile(api: PostYaps, path: string, flags: Flags): Promise<{ id: string }> {
  const bytes = new Uint8Array(readFileSync(path));
  const name = flags.name ?? basename(path);
  const detected = imageSize(bytes);
  const mime = detected?.mime ?? mimeFromName(path);
  if (!mime) throw new UsageError(`${path}: only JPEG, PNG, WebP and MP4 can be uploaded.`);
  const width = detected?.width ?? Number(flags.width);
  const height = detected?.height ?? Number(flags.height);
  const duration = flags.duration ? Number(flags.duration) : undefined;
  if (!width || !height) throw new UsageError(`${path}: pass --width and --height${mime === "video/mp4" ? " and --duration (seconds)" : ""}.`);
  if (mime === "video/mp4" && !duration) throw new UsageError(`${path}: video needs --duration in seconds.`);
  const media = await api.media.upload(new Blob([bytes], { type: mime }), { mime, name, width, height, ...(duration ? { duration } : {}) });
  return media as unknown as { id: string };
}

async function resolveTargets(api: PostYaps, wanted: string[]): Promise<string[]> {
  const { channels } = (await api.channels.list()) as { channels: Channel[] };
  const usable = channels.filter((channel) => !channel.disabled);
  const ids = new Set<string>();
  for (const raw of wanted.flatMap((value) => value.split(","))) {
    const target = raw.trim().toLowerCase();
    if (!target) continue;
    const matches =
      target === "all"
        ? usable
        : usable.filter((c) => c.id.toLowerCase() === target || c.name.toLowerCase() === target || c.platform?.toLowerCase() === target || c.provider?.toLowerCase() === target);
    if (!matches.length) throw new UsageError(`No connected account matches "${raw}". Run \`post-yaps accounts\` to see them.`);
    for (const match of matches) ids.add(match.id);
  }
  return [...ids];
}

async function main(argv: string[]): Promise<number> {
  const { values: flags, positionals } = parse(argv);
  const [command, ...rest] = positionals;
  if (flags.version) return out(VERSION), 0;
  if (flags.help || !command || command === "help") return out(HELP), 0;

  switch (command) {
    case "setup": {
      const results = runSetup(rest, Boolean(flags["dry-run"]));
      if (flags.json) return json(results), 0;
      if (!results.length) {
        out(`No supported AI tools found. Add ${MCP_URL} to your MCP client, or name one: post-yaps setup ${CLIENTS.map((c) => c.id).join("|")}`);
        return 1;
      }
      const marks = { added: "✓", present: "·", manual: "→", "would-add": "+", failed: "✗" } as const;
      for (const result of results) out(`${marks[result.outcome]} ${result.client}: ${result.detail}`);
      if (results.some((r) => r.outcome === "added")) out("\nEach tool opens a Post Yaps sign-in the first time it connects. You choose the workspace and what it may do there.");
      return results.some((r) => r.outcome === "failed") ? 1 : 0;
    }

    case "login": {
      const key = await readSecret("Paste your Post Yaps automation key: ");
      if (!key) throw new UsageError("No key entered.");
      const api = new PostYaps({ apiKey: key, baseUrl: resolveBaseUrl() });
      const info = (await api.workspace.get()) as { workspace: { name: string } };
      writeConfig({ ...readConfig(), apiKey: key });
      out(`Signed in to ${info.workspace.name}. Key saved to ${configPath()} (readable only by you).`);
      if (process.env.POST_YAPS_API_KEY) err("Note: POST_YAPS_API_KEY is set and takes priority over the saved key.");
      return 0;
    }

    case "logout":
      out(clearConfig() ? `Removed ${configPath()}. The key still works until you revoke it in Post Yaps.` : "No saved key.");
      return 0;

    case "whoami": {
      const info = (await client().workspace.get()) as {
        workspace: { name: string; id: string };
        key: { name: string; scopes: string[]; expiresAt?: number };
        billing: { plan?: string | null; status?: string };
        channels?: unknown[];
      };
      if (flags.json) return json(info), 0;
      out(`Workspace  ${info.workspace.name} (${info.workspace.id})`);
      out(`Key        ${info.key.name}, from ${resolveKey().source}${info.key.expiresAt ? `, expires ${when(info.key.expiresAt)}` : ""}`);
      out(`Can        ${info.key.scopes.join(", ")}`);
      out(`Plan       ${info.billing.plan ?? "none"} (${info.billing.status ?? "unknown"})`);
      if (Array.isArray(info.channels)) out(`Accounts   ${info.channels.length} connected`);
      if ((resolveBaseUrl() ?? DEFAULT_BASE_URL) !== DEFAULT_BASE_URL) out(`API        ${resolveBaseUrl()}`);
      return 0;
    }

    case "accounts": {
      const result = (await client().channels.list()) as { channels: Channel[] };
      if (flags.json) return json(result), 0;
      if (!result.channels.length) return out("No accounts connected yet. Connect them in the Post Yaps app: https://post.yaps.ai/app/"), 0;
      table([["ID", "PLATFORM", "NAME", "STATE"], ...result.channels.map((c) => [c.id, c.platform ?? "", c.name, c.disabled ? "disabled" : c.needsReconnect ? "reconnect needed" : "ready"])]);
      return 0;
    }

    case "draft": {
      const caption = rest.join(" ");
      if (!caption) throw new UsageError('Usage: post-yaps draft "caption" --to <account|platform|all> [--media file] [--at 2026-12-20T09:00:00Z]');
      if (!flags.to?.length) throw new UsageError("Say where it goes: --to all, --to linkedin, or --to <account id>. See `post-yaps accounts`.");
      const api = client();
      const channelIds = await resolveTargets(api, flags.to);
      const mediaIds: string[] = [];
      for (const item of flags.media ?? []) {
        if (/^https:\/\//i.test(item)) mediaIds.push(((await api.media.fromUrl({ url: item })) as { id: string }).id);
        else if (existsSync(item)) mediaIds.push((await uploadFile(api, item, flags)).id);
        else mediaIds.push(item); // an id from `post-yaps upload`
      }
      const result = (await api.posts.quick({
        caption,
        channelIds,
        ...(mediaIds.length ? { mediaIds } : {}),
        ...(flags.at ? { scheduledAt: flags.at } : {}),
        ...(flags.title ? { title: flags.title } : {}),
        ...(flags.timezone ? { timezone: flags.timezone } : {}),
      } as never)) as { post: { id: string; revision: number; scheduledAt?: unknown }; issues: { message?: string }[]; nextSteps?: string[] };
      if (flags.json) return json(result), 0;
      out(`Draft ${result.post.id} saved for ${channelIds.length} account${channelIds.length === 1 ? "" : "s"}, ${when(result.post.scheduledAt)}.`);
      if (result.issues.length) {
        out("Fix before scheduling:");
        printIssues(result.issues);
      } else if (result.post.scheduledAt) {
        out(`Publish it with: post-yaps schedule ${result.post.id} --yes`);
      } else {
        out(`Publish it with: post-yaps queue ${result.post.id} --yes, or set a time with --at.`);
      }
      return 0;
    }

    case "posts": {
      const result = (await client().posts.list({
        ...(flags.status ? { status: flags.status } : {}),
        ...(flags.limit ? { limit: Number(flags.limit) } : {}),
      } as never)) as {
        posts?: { id: string; state?: string; caption?: string; scheduledAt?: unknown }[];
        deliveries?: { id: string; postId: string; state?: string; scheduledAt?: unknown; platform?: string; channelName?: string }[];
      };
      if (flags.json) return json(result), 0;
      if (result.posts?.length) {
        out("Posts");
        table([["ID", "STATE", "PLANNED", "CAPTION"], ...result.posts.map((p) => [p.id, p.state ?? "", when(p.scheduledAt), clip(p.caption)])]);
      }
      if (result.deliveries?.length) {
        out(result.posts?.length ? "\nDeliveries" : "Deliveries");
        table([["ID", "POST", "STATE", "WHEN", "ACCOUNT"], ...result.deliveries.map((d) => [d.id, d.postId, d.state ?? "", when(d.scheduledAt), d.channelName ?? d.platform ?? ""])]);
      }
      if (!result.posts?.length && !result.deliveries?.length) out("Nothing yet.");
      return 0;
    }

    case "post": {
      if (!rest[0]) throw new UsageError("Usage: post-yaps post <id>");
      const post = (await client().posts.get(rest[0])) as { id: string; state?: string; revision: number; caption?: string; scheduledAt?: unknown; targets?: unknown[]; mediaIds?: unknown[] };
      if (flags.json) return json(post), 0;
      out(`${post.id}  ${post.state ?? ""}  revision ${post.revision}  ${when(post.scheduledAt)}`);
      out(`${post.targets?.length ?? 0} account(s), ${post.mediaIds?.length ?? 0} media`);
      out("");
      out(post.caption ?? "");
      return 0;
    }

    case "schedule":
    case "queue": {
      const id = rest[0];
      if (!id) throw new UsageError(`Usage: post-yaps ${command} <id> --yes`);
      const api = client();
      const revision = await revisionOf(api, id, flags);
      await requireApproval(flags, command === "schedule" ? "Scheduling" : "Queueing");
      const result = command === "schedule" ? await api.posts.schedule(id, { revision }) : await api.posts.queue(id, { revision, ...(flags.rhythm ? { rhythm: flags.rhythm } : {}) } as never);
      if (flags.json) return json(result), 0;
      out(`${command === "schedule" ? "Scheduled" : "Queued"} ${id}. Follow it with: post-yaps posts --status scheduled`);
      return 0;
    }

    case "upload": {
      if (!rest[0]) throw new UsageError("Usage: post-yaps upload <file>");
      const media = await uploadFile(client(), rest[0], flags);
      if (flags.json) return json(media), 0;
      out(`Uploaded ${rest[0]} as ${media.id}. Attach it with: post-yaps draft "..." --to all --media ${media.id}`);
      return 0;
    }

    case "forecast": {
      const result = await client().allowance.forecast();
      json(result);
      return 0;
    }

    case "api": {
      const [method, path] = rest;
      if (!method || !path) throw new UsageError("Usage: post-yaps api <METHOD> <path> [--data '<json>' | --data @file.json]");
      const body = flags.data ? JSON.parse(flags.data.startsWith("@") ? readFileSync(flags.data.slice(1), "utf8") : flags.data) : undefined;
      const response = await client().client.request({ method: method.toUpperCase() as "GET", url: path.startsWith("/") ? path : `/${path}`, body, headers: method.toUpperCase() === "GET" ? {} : { "Idempotency-Key": crypto.randomUUID() } } as never);
      const { data, error, response: raw } = response as unknown as { data?: unknown; error?: unknown; response: Response };
      if (!raw.ok) throw new PostYapsError(raw, error);
      json(data ?? null);
      return 0;
    }

    default:
      throw new UsageError(`Unknown command "${command}". Run post-yaps --help.`);
  }
}

main(process.argv.slice(2)).then(
  (code) => process.exit(code),
  (error: unknown) => {
    if (error instanceof PostYapsError) {
      err(`Error ${error.status}: ${error.message}`);
      printIssuesTo(error.issues);
      if (error.status === 401) err("The key is missing, expired or revoked. Run `post-yaps login` with a new one.");
      if (error.status === 402) err("This needs an active trial or plan: https://post.yaps.ai/pricing/");
      process.exit(1);
    }
    if (error instanceof UsageError || (error as { code?: string }).code?.startsWith("ERR_PARSE_ARGS")) {
      err((error as Error).message);
      process.exit(2);
    }
    err((error as Error)?.message ?? String(error));
    process.exit(1);
  },
);

function printIssuesTo(issues: { message?: string; code?: string }[] | undefined) {
  for (const issue of issues ?? []) err(`  ! ${issue.message ?? issue.code ?? JSON.stringify(issue)}`);
}
