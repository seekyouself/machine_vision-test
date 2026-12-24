cd /tmp/claude-0/s/546979038065/scratchpad
for i in $(seq 40); do
  /usr/bin/python3 src/finals.py 25 2>&1 | grep -v '^nothing to do$'
  sleep 120
done
