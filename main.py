import os
import sys
from pathlib import Path

TEXT = "A 10 ml bottle holds about two teaspoons. J’adore-inspired: 8 g jojoba; base musk 2, vanilla 1, cedar 1; heart jasmine 3, rose 2; top pear 4, bergamot 2 drops. Mix base. Add heart, then top. Macerate 48 h. Patch-test wrist; stop if irritated."


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output")


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
