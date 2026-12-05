#!/usr/bin/env bash
# Show or switch the lazy-carl CEO mode from your own terminal (an owner action, outside Claude Code).
#   ./scripts/ceo-mode.sh status | supervised | independent [--scope user|project]
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
py="$(command -v python3 || command -v python || true)"
if [ -z "$py" ]; then echo "Python 3.9 or newer is required." >&2; exit 1; fi
mode="${1:-status}"; [ $# -gt 0 ] && shift
case "$mode" in
  status) exec "$py" "$here/hooks/lazy_carl_policy.py" status "$@" ;;
  supervised|independent) exec "$py" "$here/hooks/lazy_carl_policy.py" set-mode "$mode" "$@" ;;
  *) echo "usage: $0 status | supervised | independent [--scope user|project]" >&2; exit 2 ;;
esac
