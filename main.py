"""FiveAmPayroll: one 5 A.M. text from a cheerful, faintly smug alarm clock.

The program writes a single short line to ``entry.txt`` inside the output
directory named by the ``OUTPUT_DIR`` environment variable, falling back to
``/output`` when the variable is unset. The line never changes between runs,
so repeated executions produce byte-identical output.
"""

import os
from pathlib import Path

LINE = (
    "It's 5 A.M., and I get paid in electricity and your suffering, "
    "so business is booming."
)


def main() -> None:
    """Write the alarm clock's 5 A.M. text to the output directory."""
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(LINE) <= 140
    assert LINE.endswith(".")
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
