#!/bin/bash
cd /tmp/claude-0/s/546979038065/scratchpad; PYTHONPATH=deps/numpy:deps/requests:deps/img venv/bin/python gm.py "$@"
