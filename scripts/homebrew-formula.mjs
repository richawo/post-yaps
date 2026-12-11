// Prints the Homebrew formula for a release from its checksums file.
//   node scripts/homebrew-formula.mjs 0.1.0 dist/checksums.txt > Formula/post-yaps.rb
import { readFileSync } from "node:fs";

const [version, checksumsPath] = process.argv.slice(2);
if (!version || !checksumsPath) {
  console.error("Usage: node scripts/homebrew-formula.mjs <version> <checksums.txt>");
  process.exit(2);
}

const sums = Object.fromEntries(
  readFileSync(checksumsPath, "utf8")
    .trim()
    .split("\n")
    .map((line) => line.trim().split(/\s+/))
    .map(([sha, file]) => [file.replace(/^\*/, ""), sha]),
);

const asset = (name) => {
  const file = `post-yaps-${name}.tar.gz`;
  if (!sums[file]) throw new Error(`No checksum for ${file}`);
  return `      url "https://github.com/richawo/post-yaps/releases/download/v${version}/${file}"\n      sha256 "${sums[file]}"`;
};

process.stdout.write(`class PostYaps < Formula
  desc "Draft, schedule and publish social posts from the terminal or an AI agent"
  homepage "https://post.yaps.ai"
  version "${version}"
  license "MIT"

  on_macos do
    on_arm do
${asset("darwin-arm64")}
    end
    on_intel do
${asset("darwin-x64")}
    end
  end

  on_linux do
    on_arm do
${asset("linux-arm64")}
    end
    on_intel do
${asset("linux-x64")}
    end
  end

  def install
    bin.install "post-yaps"
  end

  test do
    assert_match version.to_s, shell_output("#{bin}/post-yaps --version")
  end
end
`);
