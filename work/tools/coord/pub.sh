#!/bin/sh
# pub.sh "message" files... : commits those files (new ones too) under the runner's lock, and pushes
cd "$(dirname "$0")/../../.." || exit 1
m=$1; shift; i=0
until mkdir work/tools/addbase/.git-lock 2>/dev/null; do i=$((i+1)); [ $i -gt 60 ] && { echo busy; exit 1; }; sleep 2; done
git add -- "$@" && git commit -qm "$m" -- "$@" && { git push -q origin main || { git pull -q --rebase origin main && git push -q origin main; }; }
rmdir work/tools/addbase/.git-lock; git log --oneline -1; git status --short | head -5
