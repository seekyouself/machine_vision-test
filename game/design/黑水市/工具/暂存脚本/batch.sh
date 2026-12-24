#!/bin/bash
# batch.sh cam... : one draft run after the other room by room group, log pv/mlog
cd /tmp/claude-0/s/546979038065/scratchpad; for c in "$@"; do rm -f pv/$c.exr; done
LIMIT=2400 src/prev.sh -d "$@" > pv/mlog 2>&1; grep -v "^-rw\|cannot access" pv/mlog | cut -c1-250; for c in "$@"; do [ -f pv/$c.exr ] || echo missing $c; done
