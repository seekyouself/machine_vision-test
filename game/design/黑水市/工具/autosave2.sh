#!/bin/bash
# saves the builders' files to the work branch every 15 minutes
cd /home/user/machine_vision-test || exit 1
B=claude/confident-cannon-3cd3mb
for i in 1 2 3 4 5 6 7; do
  if [ "$(git branch --show-current)" = $B ]; then
    git add game/design game/tools game/web
    git diff --cached --quiet || git commit -qm "Autosave: work in progress, not reviewed

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_0135q2TkCdguDzNx9EZwFryf"
    timeout 90 git push -q origin $B && echo "$(date -u +%H:%M) saved $(git rev-parse --short HEAD)"
  fi
  sleep 900
done
