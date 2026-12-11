#!/bin/sh
# Installs the post-yaps command-line tool on macOS or Linux.
#
#   curl -fsSL https://post.yaps.ai/install.sh | sh
#
# Downloads the release binary for this machine from GitHub, checks it against
# the release's checksums and puts it in ~/.local/bin (or $POST_YAPS_INSTALL_DIR).
# Set POST_YAPS_VERSION=0.1.0 to pin a version. Nothing else is changed.
set -eu

repo="richawo/post-yaps"
install_dir="${POST_YAPS_INSTALL_DIR:-$HOME/.local/bin}"

fail() { echo "post-yaps install: $*" >&2; exit 1; }
need() { command -v "$1" >/dev/null 2>&1 || fail "needs $1"; }
need curl
need tar
need uname

case "$(uname -s)" in
  Darwin) os=darwin ;;
  Linux) os=linux ;;
  *) fail "unsupported system $(uname -s). On Windows, use: npx post-yaps" ;;
esac
case "$(uname -m)" in
  arm64 | aarch64) arch=arm64 ;;
  x86_64 | amd64) arch=x64 ;;
  *) fail "unsupported processor $(uname -m). Use: npx post-yaps" ;;
esac
# A shell under Rosetta reports x86_64 on Apple silicon; prefer the native build.
if [ "$os" = darwin ] && [ "$arch" = x64 ] && [ "$(sysctl -n sysctl.proc_translated 2>/dev/null || echo 0)" = 1 ]; then arch=arm64; fi

asset="post-yaps-$os-$arch.tar.gz"
if [ -n "${POST_YAPS_DOWNLOAD_BASE:-}" ]; then
  base="$POST_YAPS_DOWNLOAD_BASE"
elif [ -n "${POST_YAPS_VERSION:-}" ]; then
  base="https://github.com/$repo/releases/download/v${POST_YAPS_VERSION#v}"
else
  base="https://github.com/$repo/releases/latest/download"
fi

tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT INT TERM

echo "Downloading $asset"
curl -fsSL "$base/$asset" -o "$tmp/$asset" || fail "could not download $base/$asset"
curl -fsSL "$base/checksums.txt" -o "$tmp/checksums.txt" || fail "could not download checksums"

expected="$(grep " \*\{0,1\}$asset\$" "$tmp/checksums.txt" | cut -d' ' -f1)"
[ -n "$expected" ] || fail "no checksum listed for $asset"
if command -v sha256sum >/dev/null 2>&1; then
  actual="$(sha256sum "$tmp/$asset" | cut -d' ' -f1)"
else
  actual="$(shasum -a 256 "$tmp/$asset" | cut -d' ' -f1)"
fi
[ "$expected" = "$actual" ] || fail "checksum mismatch for $asset"

tar -xzf "$tmp/$asset" -C "$tmp"
mkdir -p "$install_dir"
mv "$tmp/post-yaps" "$install_dir/post-yaps"
chmod 755 "$install_dir/post-yaps"

echo "Installed $("$install_dir/post-yaps" --version 2>/dev/null || echo post-yaps) to $install_dir/post-yaps"
case ":$PATH:" in
  *":$install_dir:"*) ;;
  *) echo "Add it to your PATH: export PATH=\"$install_dir:\$PATH\"" ;;
esac
echo "Next: post-yaps setup   (adds Post Yaps to your AI tools)"
