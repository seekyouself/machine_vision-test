"""Render the pre-rendered rooms. See interiors.py for the options."""
import importlib
import sys
import traceback
from pathlib import Path

import interiors
import rooms_city  # noqa: F401  (registers its rooms)
import rooms_under  # noqa: F401
import rooms_civic  # noqa: F401
import rooms_deep  # noqa: F401
import rooms_side  # noqa: F401

# the big map: one file per region, each imported on its own so that a broken one cannot stop the others
for _f in ("rooms_lower", "rooms_palace", "rooms_upper", "rooms_lab_a", "rooms_lab_b"):
    if (Path(__file__).parent / f"{_f}.py").exists():
        try:
            importlib.import_module(_f)
        except Exception:  # noqa: BLE001
            print(f"!! {_f}.py was left out:", file=sys.stderr), traceback.print_exc()

if __name__ == "__main__":
    interiors.main()
