#!/bin/zsh
# Daily PostgreSQL dump + API log rotation. Installed as com.anchor.backup.
set -eu

DEPLOY_DIR="/Users/chenchun/workspace/AnchorProjects/anchor-deploy"
BACKUP_DIR="$DEPLOY_DIR/backups"
API_LOG="/Users/chenchun/Library/Logs/anchor-api.log"
KEEP_DAYS=14
MAX_LOG_BYTES=$((20 * 1024 * 1024))

mkdir -p "$BACKUP_DIR"
chmod 700 "$BACKUP_DIR"

STAMP="$(date +%Y%m%d-%H%M%S)"
OUT="$BACKUP_DIR/anchor-$STAMP.dump"

docker exec anchor-postgres sh -c \
  'PGPASSWORD="$POSTGRES_PASSWORD" pg_dump -U "$POSTGRES_USER" -d "$POSTGRES_DB" -Fc' \
  > "$OUT"
chmod 600 "$OUT"

find "$BACKUP_DIR" -name 'anchor-*.dump' -type f -mtime +$KEEP_DAYS -delete

if [ -f "$API_LOG" ]; then
  SIZE=$(stat -f%z "$API_LOG")
  if [ "$SIZE" -gt "$MAX_LOG_BYTES" ]; then
    cp "$API_LOG" "$API_LOG.$STAMP"
    gzip -f "$API_LOG.$STAMP"
    : > "$API_LOG"
  fi
fi

echo "backup ok: $OUT ($(du -h "$OUT" | cut -f1))"
