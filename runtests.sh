#!/bin/sh
cd "$(dirname "$0")"
PYTHONPATH=src python3 -m unittest discover -s src -t src -p "test_*.py" "$@"
