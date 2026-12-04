#!/bin/bash
# LaunchAgent com.copur.api-registry-sync (30 dk). Elle: tools/sync.sh [--dry]
export PATH=/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin
cd /Users/alicopur/kaneo-pm-work/api-registry || exit 1
LOCK=/tmp/api-registry-sync.lock
if ! mkdir "$LOCK" 2>/dev/null; then [ -n "$(find "$LOCK" -maxdepth 0 -mmin +25)" ] && rm -rf "$LOCK" && mkdir "$LOCK" || { echo locked; exit 0; }; fi
trap 'rm -rf "$LOCK"' EXIT
echo "[$(date '+%F %T')] api-registry-sync $*"
/opt/homebrew/bin/node tools/sync.mjs "$@"
