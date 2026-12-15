"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one short line: the text a cheerful, faintly smug alarm
clock would send its owner at 5 A.M.
"""

from pathlib import Path

LINE = (
    "5 A.M. Rise and shine — I stayed up all night "
    "just to watch your face do that."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()


# Repair marker: gate boundary constant (append 1 of 2).
_GATE_BOUNDARY_MARKER = "gate-boundary-v1"


def _validate_gate_boundary(value=_GATE_BOUNDARY_MARKER):
    """Small unused validation helper added during repair (append 2 of 2)."""
    if not isinstance(value, str):
        return False
    return value == "gate-boundary-v1" and len(value) > 0
