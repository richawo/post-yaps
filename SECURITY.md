# Security policy

## Reporting a vulnerability

Email **support@yaps.ai** with "Security" in the subject: what you found, how to reproduce it and
what an attacker could do with it. You can also report privately through this repository's
[security advisories](https://github.com/richawo/post-yaps/security/advisories/new). Please do not
open a public issue for a vulnerability.

This covers the code in this repository (the SDKs, the `post-yaps` command-line tool, `install.sh`,
the n8n node and the plugin files) and the hosted Post Yaps service at `post.yaps.ai`, including the
MCP server at `https://post.yaps.ai/mcp`.

We reply within three working days, tell you whether we can reproduce it, and keep you updated
until it is fixed. We credit reporters in the changelog unless you would rather we did not.

Please test only against your own Post Yaps workspace and your own social accounts. Do not access
other people's data, degrade the service or publish to accounts you do not own.

## Supported versions

Fixes go into the latest release of each package. Upgrade to the newest version listed in
[CHANGELOG.md](CHANGELOG.md).

## How the clients handle credentials

- MCP clients sign in with OAuth in the browser, so no key is written to disk.
- `post-yaps login` stores an automation key in `~/.config/post-yaps/config.json` (`%APPDATA%` on
  Windows), with file permissions that let only you read it. `POST_YAPS_API_KEY` in the environment
  takes its place for CI.
  Revoke keys at any time in the Post Yaps app under Settings, Automation access.
- Every SDK includes a webhook helper that checks the signature and timestamp before you trust a
  payload.
- Releases are built and published by GitHub Actions with trusted publishing. npm packages carry
  provenance, so you can check which commit built them.
