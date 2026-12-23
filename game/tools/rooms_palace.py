"""Hook: render_rooms.py loads a fixed list of files, and this free slot in it brings in the shopping mall."""
import rooms_mall  # noqa: F401

try:
    import rooms_mall2  # noqa: F401
except ModuleNotFoundError as e:
    if e.name != "rooms_mall2":
        raise
