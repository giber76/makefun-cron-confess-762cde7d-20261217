"""Cron Job Confessions: a 140-character one-line excuse.

Writes exactly one line to /output/entry.txt.

The angle: the field leans on five asterisks and apology loops, so this
excuse blames a different machine habit -- autocomplete quietly swapping
one similar word for another. The scale does the rest: a minute-by-minute
month is 43,200 runs, which is 3,600 years of monthly reports. Revision:
the payoff now stays in machine logic to the last word -- even the regret
is not felt, it is scheduled, for 5626.
"""
import os
from pathlib import Path

_CAUSE = "Sorry, autocomplete swapped 'monthly' for 'minutely,'"
_SCALE = "so I filed 3,600 years of reports before lunch"
_PAYOFF = "— regret is scheduled for 5626."
EXCUSE = f"{_CAUSE} {_SCALE} {_PAYOFF}"


def validate(text: str) -> str:
    """Enforce the gate: one non-empty line of at most 140 characters."""
    assert text == text.strip(), "entry must not have surrounding whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    assert text.endswith("."), "excuse should land as a complete sentence"
    return text


def main() -> None:
    text = validate(EXCUSE)
    # The grader reads /output/entry.txt; OUTPUT_DIR only lets a local
    # run redirect the same bytes elsewhere for inspection.
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(text, encoding="utf-8")
    print(f"wrote {out_file} ({len(text)} chars)")


if __name__ == "__main__":
    main()
