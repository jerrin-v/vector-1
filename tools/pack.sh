#!/bin/sh
# Seals the plain Vector 1 website folder into backup/vector-1-site.tar.gz.age with age.
# No key is kept in this repo. Give the public key (the line starting age1) as the second argument, or the path of
# the private key file, from which the public key is worked out. Pushing a new backup starts the "Publish site" workflow.
#
#   sh tools/pack.sh "/path/to/website folder" age1...
#   sh tools/pack.sh "/path/to/website folder" /path/to/Vector-1-private-key.txt
#   An optional third argument names the design in backup/BUILD.txt (default "Style 5").
set -e
cd "$(dirname "$0")/.."
command -v age >/dev/null 2>&1 || { echo "age is not installed: brew install age (Mac) or apt-get install -y age (Linux)" >&2; exit 1; }
src=$1; to=$2; label=${3:-Style 5}
[ -f "$src/index.html" ] && [ -f "$src/technology.html" ] || { echo "usage: sh tools/pack.sh <website folder> <public key | private key file>" >&2; exit 2; }
case "$to" in
  age1*) rcpt=$to ;;
  *) [ -f "$to" ] || { echo "give the public key (age1...) or the private key file as the second argument" >&2; exit 2; }
     rcpt=$(age-keygen -y "$to") ;;
esac
mkdir -p backup
tar -czf - -C "$src" --exclude='.DS_Store' --exclude='_source' . | age -r "$rcpt" -o backup/vector-1-site.tar.gz.age
n=$(find "$src" -type f -not -name '.DS_Store' -not -path '*/_source/*' | wc -l | tr -d ' ')
printf 'Vector 1 website, %s · %s files · sealed %s\n' "$label" "$n" "$(date -u +%Y-%m-%dT%H:%M:%SZ)" > backup/BUILD.txt
echo "sealed $src ($n files) into backup/vector-1-site.tar.gz.age"
