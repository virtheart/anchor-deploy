#!/bin/zsh
# Install com.anchor.api / com.anchor.worker / com.anchor.backup for the current user.
set -eu

DEPLOY_DIR="/Users/chenchun/workspace/AnchorProjects/anchor-deploy"
AGENTS="$HOME/Library/LaunchAgents"

chmod +x "$DEPLOY_DIR/ops/backup.sh"
mkdir -p "$AGENTS" "$HOME/Library/Logs"

cp "$DEPLOY_DIR/ops/com.anchor.api.plist" "$AGENTS/"
cp "$DEPLOY_DIR/ops/com.anchor.worker.plist" "$AGENTS/"
cp "$DEPLOY_DIR/ops/com.anchor.backup.plist" "$AGENTS/"

launchctl bootout "gui/$(id -u)/com.anchor.api" 2>/dev/null || true
launchctl bootout "gui/$(id -u)/com.anchor.worker" 2>/dev/null || true
launchctl bootout "gui/$(id -u)/com.anchor.backup" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$AGENTS/com.anchor.api.plist"
launchctl bootstrap "gui/$(id -u)" "$AGENTS/com.anchor.worker.plist"
launchctl bootstrap "gui/$(id -u)" "$AGENTS/com.anchor.backup.plist"

launchctl print "gui/$(id -u)/com.anchor.api" | head -5
