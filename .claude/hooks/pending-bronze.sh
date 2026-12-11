#!/usr/bin/env bash
# SessionStart hook: report bronze files that still need compiling (no silver file, or sha1 changed).
# The hash ignores line endings (every CR is removed first), so a CRLF -> LF rewrite is not a change.
# Read-only: prints a note into the session context, never writes.
cd "$(dirname "$0")/../.." || exit 0
# Reads both the top-level `bronze_sha1:` line and indented entries of a `superseded:` list.
known=$(grep -rhsE '^[[:space:]]*(- )?bronze_sha1:' silver | sed -E 's/.*bronze_sha1:[[:space:]]*//' | cut -c1-12)
pending=()
while IFS= read -r -d '' f; do
  h=$(tr -d '\r' <"$f" | sha1sum | cut -c1-12)
  grep -qx "$h" <<<"$known" || pending+=("${f#bronze/}")
done < <(find bronze -name '*.md' -not -path '*/attachments/*' -print0)
n=${#pending[@]}
[ "$n" -eq 0 ] && exit 0
echo "Knowledge base: $n bronze file(s) pending compile (new or changed since last silver):"
printf '  - %s\n' "${pending[@]}"
echo "Run \"compile\" now, or let the nightly task kb-nightly-compile (18:00) handle it."
