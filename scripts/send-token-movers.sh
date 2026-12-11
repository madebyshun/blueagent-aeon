#!/usr/bin/env bash
set -euo pipefail
MSG=$(cat "$1")
./notify "$MSG"
