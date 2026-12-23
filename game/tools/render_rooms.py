"""Render the pre-rendered rooms. See interiors.py for the options."""
import interiors
import rooms_city  # noqa: F401  (registers its rooms)
import rooms_under  # noqa: F401
import rooms_civic  # noqa: F401
import rooms_deep  # noqa: F401
import rooms_side  # noqa: F401

if __name__ == "__main__":
    interiors.main()
