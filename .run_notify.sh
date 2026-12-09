#!/usr/bin/env bash
set -euo pipefail
mkdir -p .pending-notify
MSG=$(cat .security_digest_msg.txt)
./notify "$MSG"
