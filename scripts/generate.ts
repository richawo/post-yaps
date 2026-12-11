// Regenerates both clients from the API contract.
//
//   bun scripts/generate.ts            fetch the live contract, then generate
//   bun scripts/generate.ts --offline  generate from the committed openapi.json
//
// openapi.json is committed so every release records the exact contract it was
// built from. Generated code is never edited by hand; CI fails when it is stale.
import { readFileSync, writeFileSync } from "node:fs";
import { execFileSync } from "node:child_process";
import { fileURLToPath } from "node:url";

const CONTRACT_URL = "https://post.yaps.ai/api/v1/openapi.json";
const here = (path: string) => fileURLToPath(new URL(path, import.meta.url));
const contractPath = here("../openapi.json");

if (!process.argv.includes("--offline")) {
  const response = await fetch(CONTRACT_URL, { headers: { accept: "application/json" } });
  if (!response.ok) throw new Error(`Could not fetch ${CONTRACT_URL}: HTTP ${response.status}`);
  const contract = await response.json();
  writeFileSync(contractPath, JSON.stringify(contract, null, 1) + "\n");
}

const contract = JSON.parse(readFileSync(contractPath, "utf8"));
execFileSync("npx", ["openapi-ts"], { cwd: here("../typescript/"), stdio: "inherit" });
execFileSync(
  "uvx",
  ["--from", "openapi-python-client==0.29.1", "openapi-python-client", "generate", "--path", "../openapi.json", "--config", "openapi-python-client.yml", "--meta", "none", "--output-path", "src/post_yaps/generated", "--overwrite"],
  { cwd: here("../python/"), stdio: "inherit" },
);
console.log(`Generated from contract ${contract.info.version}`);
