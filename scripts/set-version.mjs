#!/usr/bin/env node
// Sets one version across every package: node scripts/set-version.mjs 0.1.1
// The release workflow refuses a tag that does not match all of them.
import { readFileSync, writeFileSync } from "node:fs";
import { fileURLToPath } from "node:url";

const version = process.argv[2];
if (!/^\d+\.\d+\.\d+(-[0-9A-Za-z.]+)?$/.test(version ?? "")) {
  console.error("Usage: node scripts/set-version.mjs <version>, for example 0.1.1");
  process.exit(2);
}

const root = fileURLToPath(new URL("..", import.meta.url));
const files = [
  ["typescript/package.json", /("version": ")[^"]+(")/],
  ["typescript/src/version.ts", /(VERSION = ")[^"]+(")/],
  ["python/pyproject.toml", /(^version = ")[^"]+(")/m],
  ["python/src/post_yaps/__init__.py", /(__version__ = ")[^"]+(")/],
  ["n8n/package.json", /("version": ")[^"]+(")/],
  ["go/client.go", /(const Version = ")[^"]+(")/],
  ["php/src/Client.php", /(const VERSION = ')[^']+(')/],
  ["ruby/lib/post_yaps/version.rb", /(VERSION = ")[^"]+(")/],
  ["rust/Cargo.toml", /(^version = ")[^"]+(")/m],
  ["dotnet/PostYaps/PostYaps.csproj", /(<Version>)[^<]+(<\/Version>)/],
  ["dotnet/PostYaps/PostYapsClient.cs", /(const string Version = ")[^"]+(")/],
];

for (const [file, pattern] of files) {
  const path = root + file;
  const text = readFileSync(path, "utf8");
  if (!pattern.test(text)) throw new Error(`No version found in ${file}`);
  writeFileSync(path, text.replace(pattern, `$1${version}$2`));
  console.log(`${file} -> ${version}`);
}
console.log("Also refresh the lockfiles: (cd typescript && npm install --package-lock-only) and (cd n8n && npm install --package-lock-only).");
