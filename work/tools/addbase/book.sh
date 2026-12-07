#!/bin/sh
# Runs one headless writer on a prompt file (used for the course books): book.sh PROMPTFILE LOG MODEL
cd "$(dirname "$0")/../../.." || exit 1
CLAUDE_CODE_OAUTH_TOKEN="$(tr -d '[:space:]' < "$HOME/.config/claude-runner-token")" exec claude -p "$(cat "$1")" --model "$3" --permission-mode bypassPermissions > "$2" 2>&1
