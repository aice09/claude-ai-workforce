#!/usr/bin/env python3
"""SEO toolkit for the lazy-carl `seo-specialist` agent. Run `python3 seo.py --help`.

Works on Linux, macOS, WSL and Windows (use `python` or `py` in PowerShell).
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from seo_toolkit.cli import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())
