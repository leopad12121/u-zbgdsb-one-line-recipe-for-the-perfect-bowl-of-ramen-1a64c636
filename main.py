#!/usr/bin/env python3
"""Write the one-line ramen recipe to /output/entry.txt.

The competition asks for one sentence of 200 characters or fewer: a
complete ramen recipe someone could cook tonight. The line names how
the broth is built (chicken stock simmered with ginger, garlic and
shiitake), the seasoning (miso, soy and sesame oil), the noodles and
their timing (2 minutes), the toppings (jammy egg, spring onion),
and one memorable trick: whisking a raw yolk into the hot broth,
which emulsifies into a tonkotsu-like silk without twelve hours of
pork bones.

Set MAKEFUN_OUTPUT_DIR to redirect the output directory for local
tests; by default the entry is written to /output/entry.txt.
"""

import os
from pathlib import Path

MESSAGE = (
    "Simmer chicken stock, ginger, garlic and shiitake 10 minutes; "
    "season with miso, soy and sesame oil, boil noodles 2 minutes, top "
    "with jammy egg and spring onion, whisk in a raw yolk for tonkotsu "
    "silk."
)


def main() -> None:
    assert "\n" not in MESSAGE, "entry must be a single line"
    assert MESSAGE.strip(), "entry must not be only white space"
    assert 1 <= len(MESSAGE) <= 200, f"length {len(MESSAGE)} outside 1-200"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(MESSAGE + "\n", encoding="utf-8")
    entry_path.chmod(0o644)
    print(f"wrote {len(MESSAGE)} chars to {entry_path}")


if __name__ == "__main__":
    main()
