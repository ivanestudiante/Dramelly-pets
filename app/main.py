import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.controlador import app  # noqa: E402


def main() -> None:
    app()


if __name__ == "__main__":
    main()
