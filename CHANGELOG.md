# Changelog

Changes to the Post Yaps SDKs, command-line tool, n8n node and agent files in this repository. Every
package shares one version number and is released together from a `v*` tag. Changes to the hosted
Post Yaps service and API are listed at https://post.yaps.ai/docs/.

## 0.1.2 (12 December 2026)

n8n node fixes found by running every operation in a real n8n 2.50.9 instance.

- **n8n:** requests with no fields set (for example restoring an archived posting rhythm) now send
  `{}`. n8n drops an empty JSON object body, and the API rejected the request.
- **n8n:** when the API refuses a request, the n8n error now shows the API's own message and the
  HTTP status instead of a generic "Bad request".
- The n8n node source stays in GitHub's release archive, so n8n's verification scanner can read it.
- No changes to the other clients apart from the version number.

## 0.1.1 (12 December 2026)

The first release on every registry from one tag.

- Published to PyPI (`post-yaps`), RubyGems (`post_yaps`), crates.io (`post-yaps`), NuGet
  (`PostYaps`), Packagist (`yaps/post-yaps`) and the Go module proxy
  (`github.com/richawo/post-yaps/go`), all by trusted publishing from GitHub Actions.
- npm packages are published with provenance.
- **n8n:** every API operation is now in the node, split into one file per resource: posts,
  accounts, deliveries, media, posting rhythms, the posting queue, reviews, insights, captions,
  stock photos, allowance, setup, progress, webhooks and the workspace.
- Package descriptions and keywords rewritten so people and agents can find them.

## 0.1.0 (11 December 2026)

First release.

- TypeScript and Python clients generated from the live API contract (`openapi.json`).
- Go, PHP, Ruby, Rust and .NET clients with the same method names, generated from
  `scripts/operations.json`.
- The `post-yaps` command-line tool: `setup` adds the MCP server to Claude Code, Codex, Gemini CLI,
  Cursor, VS Code and Windsurf; `login`, `accounts`, `draft`, `schedule` and `api` for scripts.
- `install.sh` and a Homebrew formula (`brew install richawo/tap/post-yaps`).
- The `n8n-nodes-post-yaps` community node.
- MCP configuration, Claude Code and Cursor plugin manifests, the Gemini CLI extension and the agent
  skill (added 1 December 2026).
