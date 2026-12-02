#!/bin/sh
# Seals the plain Vector 1 website folder into backup/ with the backup public key (keys/backup-recipient.txt).
# Sealing needs no secret: only the private key (the SITE_BACKUP_KEY secret, and the key file on Jerrin's Mac)
# can open it again. Pushing a new backup starts the "Publish site" workflow.
#
#   sh tools/pack.sh "/path/to/Style 4" "Change line for the log"
set -e
cd "$(dirname "$0")/.."
command -v age >/dev/null 2>&1 || { echo "age is not installed: brew install age (Mac) or apt-get install -y age (Linux)" >&2; exit 1; }
src=$1
[ -f "$src/index.html" ] && [ -f "$src/technology.html" ] || { echo "usage: sh tools/pack.sh <site folder> (the folder with index.html, technology.html, img/ ...)" >&2; exit 2; }
mkdir -p backup
tar -czf - -C "$src" --exclude='.DS_Store' --exclude='_source' . | age -R keys/backup-recipient.txt -o backup/vector-1-site.tar.gz.age
n=$(find "$src" -type f -not -name '.DS_Store' -not -path '*/_source/*' | wc -l | tr -d ' ')
printf 'Vector 1 website, Style 4 · %s files · sealed %s\n' "$n" "$(date -u +%Y-%m-%dT%H:%M:%SZ)" > backup/BUILD.txt
echo "sealed $src ($n files) into backup/vector-1-site.tar.gz.age"
