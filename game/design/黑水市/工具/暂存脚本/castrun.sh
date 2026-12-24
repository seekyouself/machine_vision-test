# castrun.sh <jobs> kind... : builds figures, <jobs> at a time
cd /tmp/claude-0/s/546979038065/scratchpad; export PYTHONUNBUFFERED=1 PEOPLE_CACHE=$PWD/out/simcache PYTHONPATH=deps/numpy:deps/img:deps/geo; J=$1; shift
printf '%s\n' "$@" | xargs -P $J -I{} sh -c 'timeout 1200 venv/bin/python /home/user/machine_vision-test/game/tools/people/cast.py {} out/cast > out/cast/{}.log 2>&1; echo {} $? >> out/cast/done.txt'
