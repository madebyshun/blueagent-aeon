#!/usr/bin/env bash
set -euo pipefail
cd /home/runner/work/blueagent-aeon/blueagent-aeon
./notify "$(cat /tmp/github-trending-msg.txt)"
