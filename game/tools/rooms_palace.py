"""Hook: render_rooms.py loads a fixed list of files, and this free slot in it brings in the shopping mall."""
import importlib

import rooms_mall  # noqa: F401

for _n in ("rooms_mall2", "rooms_mall3", "rooms_aqua", "rooms_aqua2", "rooms_lab_low"):
    try:
        importlib.import_module(_n)
    except ModuleNotFoundError as e:
        if e.name != _n:
            raise
