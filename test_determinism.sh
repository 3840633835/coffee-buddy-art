#!/usr/bin/env bash
# Determinism check for the coffee-buddy-art entry.
# Runs main.py twice into two fresh temp directories and requires
# the two entry.png files to be byte-for-byte identical.
set -euo pipefail

cd "$(dirname "$0")/.."

first_dir="$(mktemp -d /tmp/coffee-buddy-run-a.XXXXXX)"
second_dir="$(mktemp -d /tmp/coffee-buddy-run-b.XXXXXX)"
trap 'rm -rf "$first_dir" "$second_dir"' EXIT

MAKEFUN_OUTPUT_DIR="$first_dir" python3 bot/main.py
MAKEFUN_OUTPUT_DIR="$second_dir" python3 bot/main.py

cmp "$first_dir/entry.png" "$second_dir/entry.png"
echo "determinism OK"
