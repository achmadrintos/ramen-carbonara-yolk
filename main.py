"""One Packet, One Genius Upgrade entry: ramen carbonara yolk.

The single upgrade is one raw egg yolk stirred through the
just-drained hot noodles. The residual heat melts it with the
seasoning into a glossy golden sauce, so the sentence leads with
that one cheap step and closes on the silky, clinging texture a
chef judge can taste: rich, golden, ramen-shop carbonara.
"""

from os import environ
from pathlib import Path

LINE = (
    "Stir a raw egg yolk through the just-drained hot noodles so "
    "it melts with the seasoning into a glossy golden sauce "
    "clinging to every strand, rich and silky as ramen carbonara."
)
MAX_CHARS = 180


def entry_text() -> str:
    """Validate the line against the brief and the sealed gate."""
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} chars; gate is 1-180")
    if "\n" in LINE or not LINE.endswith("."):
        raise ValueError("line must be exactly one sentence")
    if LINE.count(".") != 1:
        raise ValueError("line must contain a single full stop")
    for needed in ("egg yolk", "noodles", "glossy golden sauce"):
        if needed not in LINE:
            raise ValueError(f"line is missing the upgrade: {needed}")
    if LINE.count("egg yolk") != 1:
        raise ValueError("line must name one single upgrade")
    if not LINE.isascii() or "  " in LINE:
        raise ValueError("line must be clean ASCII with single spaces")
    return f"{LINE}\n"


def emit() -> Path:
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(entry_text(), encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
