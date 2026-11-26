import os
import sys
import unicodedata
from pathlib import Path

EXCUSE = "Sorry, I double-booked: I'm hosting a solo retrospective on why this meeting has no agenda, no owner, and somehow fourteen attendees."


def vet(raw):
    # Fresh guard designed after the first local run: normalise to NFC so
    # visually identical text cannot smuggle in combining marks that change
    # the character count, then reject any control or format character and
    # require a clean UTF-8 round trip before anything is written.
    text = unicodedata.normalize("NFC", raw).strip()
    if not text:
        raise ValueError("empty excuse")
    if len(text) > 200:
        raise ValueError("excuse too long")
    for ch in text:
        if unicodedata.category(ch) in ("Cc", "Cf", "Cs"):
            raise ValueError("control or format character in excuse")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("utf-8 round trip failed")
    return text


def main():
    try:
        text = vet(EXCUSE)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
