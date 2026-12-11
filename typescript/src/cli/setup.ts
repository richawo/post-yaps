// `post-yaps setup`: adds the hosted Post Yaps MCP server to the AI tools on this
// machine. Each client signs in with OAuth the first time it connects, so no key
// is written anywhere. Existing entries are left alone, and JSON files are only
// changed when they parse, with a backup kept beside them.
import { spawnSync } from "node:child_process";
import { copyFileSync, existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { homedir } from "node:os";
import { delimiter, dirname, join } from "node:path";

export const MCP_URL = "https://post.yaps.ai/mcp";
export const SERVER_NAME = "post-yaps";

export type Outcome = "added" | "present" | "manual" | "would-add" | "failed";
export interface Result {
  client: string;
  outcome: Outcome;
  detail: string;
}

interface Client {
  id: string;
  name: string;
  detect(): boolean;
  install(dryRun: boolean): Result;
}

const home = homedir();

export function onPath(command: string): boolean {
  const extensions = process.platform === "win32" ? (process.env.PATHEXT ?? ".EXE;.CMD;.BAT").split(";") : [""];
  return (process.env.PATH ?? "").split(delimiter).some((dir) => dir && extensions.some((ext) => existsSync(join(dir, command + ext))));
}

function run(command: string, args: string[], interactive = false): { ok: boolean; output: string } {
  const result = spawnSync(command, args, { encoding: "utf8", stdio: interactive ? "inherit" : "pipe", shell: process.platform === "win32" });
  return { ok: result.status === 0, output: `${result.stdout ?? ""}${result.stderr ?? ""}`.trim() };
}

const fileContains = (path: string, text: string) => existsSync(path) && readFileSync(path, "utf8").includes(text);

/** Adds `entry` under `mcpServers.post-yaps` in a JSON config file, keeping everything else. */
function addToJsonConfig(name: string, path: string, entry: Record<string, unknown>, dryRun: boolean): Result {
  let config: { mcpServers?: Record<string, unknown> } = {};
  if (existsSync(path)) {
    try {
      config = JSON.parse(readFileSync(path, "utf8") || "{}");
    } catch {
      return { client: name, outcome: "failed", detail: `${path} is not plain JSON, so it was left unchanged. Add ${JSON.stringify({ [SERVER_NAME]: entry })} under "mcpServers" yourself.` };
    }
  }
  if (config.mcpServers?.[SERVER_NAME]) return { client: name, outcome: "present", detail: `already in ${path}` };
  if (dryRun) return { client: name, outcome: "would-add", detail: `would add to ${path}` };
  if (existsSync(path)) copyFileSync(path, `${path}.bak`);
  else mkdirSync(dirname(path), { recursive: true });
  config.mcpServers = { ...config.mcpServers, [SERVER_NAME]: entry };
  writeFileSync(path, JSON.stringify(config, null, 2) + "\n");
  return { client: name, outcome: "added", detail: `added to ${path}` };
}

function viaCommand(name: string, present: () => boolean, command: string, args: string[], dryRun: boolean, interactive = false): Result {
  if (present()) return { client: name, outcome: "present", detail: "already configured" };
  const shown = `${command} ${args.join(" ")}`;
  if (dryRun) return { client: name, outcome: "would-add", detail: `would run: ${shown}` };
  const result = run(command, args, interactive);
  return result.ok
    ? { client: name, outcome: "added", detail: `ran: ${shown}` }
    : { client: name, outcome: "failed", detail: `${shown} failed${result.output ? `: ${result.output.split("\n")[0]}` : ""}` };
}

const vscodeUserDir = () =>
  process.platform === "darwin"
    ? join(home, "Library", "Application Support", "Code", "User")
    : process.platform === "win32"
      ? join(process.env.APPDATA ?? home, "Code", "User")
      : join(home, ".config", "Code", "User");

const claudeDesktopInstalled = () =>
  process.platform === "darwin"
    ? existsSync("/Applications/Claude.app") || existsSync(join(home, "Applications", "Claude.app"))
    : process.platform === "win32"
      ? existsSync(join(process.env.APPDATA ?? home, "Claude"))
      : false;

export const CLIENTS: Client[] = [
  {
    id: "claude-code",
    name: "Claude Code",
    detect: () => onPath("claude"),
    install: (dryRun) =>
      viaCommand("Claude Code", () => run("claude", ["mcp", "get", SERVER_NAME]).ok, "claude", ["mcp", "add", "--transport", "http", "--scope", "user", SERVER_NAME, MCP_URL], dryRun),
  },
  {
    id: "codex",
    name: "Codex CLI",
    detect: () => onPath("codex"),
    install: (dryRun) =>
      viaCommand("Codex CLI", () => fileContains(join(process.env.CODEX_HOME ?? join(home, ".codex"), "config.toml"), `[mcp_servers.${SERVER_NAME}]`), "codex", ["mcp", "add", SERVER_NAME, "--url", MCP_URL], dryRun),
  },
  {
    id: "gemini",
    name: "Gemini CLI",
    detect: () => onPath("gemini"),
    install: (dryRun) =>
      viaCommand("Gemini CLI", () => existsSync(join(home, ".gemini", "extensions", SERVER_NAME)), "gemini", ["extensions", "install", "https://github.com/richawo/post-yaps"], dryRun, true),
  },
  {
    id: "cursor",
    name: "Cursor",
    detect: () => existsSync(join(home, ".cursor")),
    install: (dryRun) => addToJsonConfig("Cursor", join(home, ".cursor", "mcp.json"), { url: MCP_URL }, dryRun),
  },
  {
    id: "vscode",
    name: "VS Code",
    detect: () => onPath("code"),
    install: (dryRun) =>
      viaCommand("VS Code", () => fileContains(join(vscodeUserDir(), "mcp.json"), `"${SERVER_NAME}"`), "code", ["--add-mcp", JSON.stringify({ name: SERVER_NAME, type: "http", url: MCP_URL })], dryRun),
  },
  {
    id: "windsurf",
    name: "Windsurf",
    detect: () => existsSync(join(home, ".codeium", "windsurf")),
    install: (dryRun) => addToJsonConfig("Windsurf", join(home, ".codeium", "windsurf", "mcp_config.json"), { serverUrl: MCP_URL }, dryRun),
  },
  {
    id: "claude-desktop",
    name: "Claude app",
    detect: claudeDesktopInstalled,
    install: () => ({ client: "Claude app", outcome: "manual", detail: `in Claude, open Settings, Connectors, Add custom connector, and paste ${MCP_URL}` }),
  },
];

export function runSetup(requested: string[], dryRun: boolean): Result[] {
  const unknown = requested.filter((id) => id !== "all" && !CLIENTS.some((client) => client.id === id));
  if (unknown.length) throw new Error(`Unknown client: ${unknown.join(", ")}. Choose from ${CLIENTS.map((c) => c.id).join(", ")}.`);
  const chosen = requested.length === 0 || requested.includes("all") ? CLIENTS.filter((client) => requested.includes("all") || client.detect()) : CLIENTS.filter((client) => requested.includes(client.id));
  return chosen.map((client) => {
    try {
      return client.install(dryRun);
    } catch (error) {
      return { client: client.name, outcome: "failed" as const, detail: (error as Error).message };
    }
  });
}
