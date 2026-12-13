"""Write the fridge-light line for make.fun."""

import os
import sys
from pathlib import Path

TEXT = "Half a birthday cake at 3:12. She says she wanted to check the candles. The candles are gone. Dad will get blamed at breakfast, same as last year."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    target = Path(output_dir)
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
