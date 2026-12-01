#!/bin/sh
# Determinism check: two runs must produce byte-identical output.
set -e
cd "$(dirname "$0")"
rm -rf /tmp/buddy-out1 /tmp/buddy-out2
MAKEFUN_OUTPUT_DIR=/tmp/buddy-out1 python3 -P -s main.py
MAKEFUN_OUTPUT_DIR=/tmp/buddy-out2 python3 -P -s main.py
cmp /tmp/buddy-out1/entry.png /tmp/buddy-out2/entry.png
cmp /tmp/buddy-out1/entry.png coffee-buddy.png
echo "determinism OK"
