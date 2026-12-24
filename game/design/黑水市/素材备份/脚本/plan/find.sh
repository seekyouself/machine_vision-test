#!/bin/bash
cd /tmp/claude-0/s/546979038065/scratchpad; export PYTHONPATH=deps/numpy:deps/requests:deps/img PYTHONWARNINGS=ignore
for r in "$@"; do timeout 900 venv/bin/python plan/camfind.py $r ${N:-110} 2>&1 | grep -v "cycles\|WARN\|=\["; done
