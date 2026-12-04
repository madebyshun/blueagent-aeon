#!/usr/bin/env bash
set -euo pipefail
MSG=$(cat /tmp/token_movers_msg.txt)
./notify "$MSG"
