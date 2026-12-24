import sys; sys.path.insert(0,'/home/user/machine_vision-test/game/tools')
import fetch_assets as f; from pathlib import Path
j=f.jobs_for(('models',sys.argv[1])) if False else None
print(f.jobs_for.__doc__)
