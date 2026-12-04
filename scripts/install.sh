#!/usr/bin/env bash
# Install the workforce into ~/.claude (backs up first; asks before overwriting local changes).
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
py="$(command -v python3 || command -v python || true)"
if [ -z "$py" ]; then echo "Python 3.9 or newer is required." >&2; exit 1; fi
exec "$py" "$here/workforce.py" install "$@"
