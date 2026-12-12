# Contributing

Thanks for helping improve the Post Yaps clients. Bug reports, fixes, examples and new integrations
are all welcome.

## Before you start

- **Bugs:** open an issue with the package and version, what you ran and what came back. Remove
  your automation key, post text you do not want public and any account IDs first.
- **Security problems:** do not open an issue. Follow [SECURITY.md](SECURITY.md).
- **Bigger changes** (a new language, a new integration, a change to generated code): open an issue
  first so we can agree the shape before you spend time on it.
- **Questions about your account or billing:** email support@yaps.ai.

## How the repository is built

Most client code is generated, so edit the source, not the output:

| To change | Edit | Then run |
| --- | --- | --- |
| The API contract | Nothing: it comes from the live service | `bun scripts/generate.ts` |
| TypeScript and Python clients | `openapi.json` via the generator | `bun scripts/generate.ts --offline` |
| Go, PHP, Ruby, Rust and .NET resource methods | `scripts/operations.json` or `scripts/generate-clients.ts` | `bun scripts/generate-clients.ts` |
| Hand-written helpers (retries, uploads, webhooks, the CLI) | The files under each language folder | That language's tests |
| The n8n node | `n8n/nodes/PostYaps/` | `npm run lint && npm run build` in `n8n/` |

CI fails if regenerating changes anything, so commit the generated files with your change.

## Running the tests

| Package | Command |
| --- | --- |
| TypeScript and the CLI | `cd typescript && npm ci && npx tsc --noEmit && bun test` |
| Python | `cd python && uv run pytest -q` |
| Go | `cd go && go test ./...` |
| PHP | `composer dump-autoload && php php/tests/run.php` |
| Ruby | `cd ruby && ruby -Ilib test/client_test.rb` |
| Rust | `cd rust && cargo test` |
| .NET | `cd dotnet && dotnet test PostYaps.sln` |
| n8n | `cd n8n && npm ci && npm run lint && npm run build` |

Tests use mocked HTTP responses and never reach `post.yaps.ai`. If you test against the real service,
use your own workspace and draft-only keys, and never commit a key.

## Pull requests

- One change per pull request, with a short description of what changed and why.
- Keep the same method names across languages, so an example in one translates to the others.
- Do not bump version numbers. Releases are cut by the maintainers: one `v*` tag publishes every
  package.
- By sending a pull request you agree your contribution is licensed under the MIT licence in
  [LICENSE](LICENSE).
