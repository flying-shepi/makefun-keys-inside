#!/usr/bin/env python3
"""make.fun one-line contest entry: the keys locked themselves inside."""

import os

MESSAGE = "After resting on the greasy stove hood beside a raw chicken leg until 8:10, we locked the deadbolt out of self-respect—knock like a tenant."


def main() -> None:
    assert 1 <= len(MESSAGE) <= 200, f"MESSAGE length {len(MESSAGE)} out of range"
    assert "\n" not in MESSAGE, "MESSAGE must not contain a newline"

    print(MESSAGE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(MESSAGE)
    else:
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(MESSAGE)
        except OSError:
            pass


if __name__ == "__main__":
    main()
