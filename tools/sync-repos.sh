#!/bin/sh
# Keep the repositories that live with UshaOS checked out inside it:
#   lexe/         .LEXE (ADR 0006: shipped natively, pinned by commit)
#   patentpurge/  Patent Purge (ADR 0015: integrated, not controlled; private)
# Both are gitignored and keep their own history and remote; nothing here is
# copied into UshaOS's public history. First run clones from the sibling
# checkout (../.lexe, ../PatentPurge) and takes over its origin; later runs
# fast-forward only, and never touch a checkout with local changes.
#   sh tools/sync-repos.sh [lexe|patentpurge]...
set -eu
cd "$(dirname "$0")/.."
sync_one() { # name sibling
	dest=$1 src=../$2
	if [ -d "$dest/.git" ]; then
		if [ -n "$(git -C "$dest" status --porcelain)" ]; then
			echo "$dest: local changes, not syncing"; return 0; fi
		git -C "$dest" pull --ff-only --quiet && echo "$dest: $(git -C "$dest" log --oneline -1)"
		return 0
	fi
	[ -d "$src/.git" ] || { echo "$dest: no checkout at $src yet"; return 0; }
	url=$(git -C "$src" remote get-url origin 2>/dev/null || true)
	git clone --quiet "$src" "$dest"
	[ -n "$url" ] && git -C "$dest" remote set-url origin "$url"
	git -C "$dest" fetch --quiet origin 2>/dev/null || true
	echo "$dest: cloned, $(git -C "$dest" log --oneline -1)"
}
[ $# -gt 0 ] || set -- lexe patentpurge
for r in "$@"; do
	case $r in
	lexe) sync_one lexe .lexe ;;
	patentpurge) sync_one patentpurge PatentPurge ;;
	*) echo "unknown repository: $r" >&2; exit 2 ;;
	esac
done
