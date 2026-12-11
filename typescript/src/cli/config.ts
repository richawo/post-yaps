import { chmodSync, existsSync, mkdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { homedir } from "node:os";
import { join } from "node:path";

export interface CliConfig {
  apiKey?: string;
  baseUrl?: string;
}

/** ~/.config/post-yaps on macOS and Linux (or $XDG_CONFIG_HOME), %APPDATA%\post-yaps on Windows. */
export function configDir(): string {
  if (process.env.POST_YAPS_CONFIG_DIR) return process.env.POST_YAPS_CONFIG_DIR;
  if (process.platform === "win32" && process.env.APPDATA) return join(process.env.APPDATA, "post-yaps");
  return join(process.env.XDG_CONFIG_HOME || join(homedir(), ".config"), "post-yaps");
}

export const configPath = () => join(configDir(), "config.json");

export function readConfig(): CliConfig {
  try {
    return JSON.parse(readFileSync(configPath(), "utf8")) as CliConfig;
  } catch {
    return {};
  }
}

/** The key file is readable by its owner only. */
export function writeConfig(config: CliConfig): void {
  mkdirSync(configDir(), { recursive: true, mode: 0o700 });
  writeFileSync(configPath(), JSON.stringify(config, null, 2) + "\n", { mode: 0o600 });
  if (process.platform !== "win32") chmodSync(configPath(), 0o600);
}

export function clearConfig(): boolean {
  if (!existsSync(configPath())) return false;
  rmSync(configPath());
  return true;
}

/** The environment wins over the saved key, so CI and agents can override it per run. */
export function resolveKey(): { key?: string; source?: "environment" | "config" } {
  if (process.env.POST_YAPS_API_KEY) return { key: process.env.POST_YAPS_API_KEY, source: "environment" };
  const saved = readConfig().apiKey;
  return saved ? { key: saved, source: "config" } : {};
}

export const resolveBaseUrl = (): string | undefined => process.env.POST_YAPS_BASE_URL || readConfig().baseUrl;
