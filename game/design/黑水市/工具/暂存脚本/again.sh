while pgrep -f castrun.sh > /dev/null; do sleep 2; done
exec bash /tmp/claude-0/s/546979038065/scratchpad/src/castrun.sh 2 "$@"
