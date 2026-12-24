S=/tmp/claude-0/s/546979038065/scratchpad; G=/home/user/machine_vision-test/game
rm -rf $S/pack; mkdir -p $S/pack/game/web; cp -r $G/design $S/pack/game/; cd $G/web; cp -r assets src scripts test *.mjs *.json index.html $S/pack/game/web/; ln -s $G/web/node_modules $S/pack/game/web/node_modules
cd $S; PYTHONPATH=deps/numpy:deps/img venv/bin/python tst/ph.py $S/pack/game/web && cd pack/game/web && DRAFTS=1 node build.mjs 2>&1 | tail -3 | cut -c1-300
