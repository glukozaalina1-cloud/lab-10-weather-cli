"""Точка входа для запуска CLI из исходного дерева проекта."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from weathercli.cli import main

if __name__ == "__main__":
    sys.exit(main())
