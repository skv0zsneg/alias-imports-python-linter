import argparse
import sys
from pathlib import Path

from alias_imports_python_linter.validator import validate


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("file", type=str)

    args = parser.parse_args()

    file_path = Path(args.file)
    if not file_path.exists():
        sys.exit(1)

    with open(file_path) as f:
        validate(f.read(), str(file_path))


if __name__ == "__main__":
    main()
