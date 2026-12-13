#!/usr/bin/env sh
set -eu
PYTHONPATH=src python -m unittest discover -s tests -v
python scripts/check_docs.py
python scripts/audit_repo_consistency.py
