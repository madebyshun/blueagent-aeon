#!/usr/bin/env bash
set -euo pipefail
./notify "$(cat sec_digest_msg.txt)"
