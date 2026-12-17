"""Re-export helpers from the root generate_log module for package imports."""

from pathlib import Path
import sys

_LIB_DIR = Path(__file__).resolve().parent
_ROOT_DIR = _LIB_DIR.parent

if __name__ == "__main__":
    sys.path = [p for p in sys.path if Path(p or ".").resolve() != _LIB_DIR]
if str(_ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(_ROOT_DIR))

from generate_log import (  # noqa: E402, F401
    DEFAULT_API_URL,
    fetch_data,
    generate_log,
    main,
)

if __name__ == "__main__":
    main()
