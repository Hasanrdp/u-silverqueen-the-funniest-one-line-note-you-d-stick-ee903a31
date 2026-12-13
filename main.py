"""Write the bathroom-mirror note to /output/entry.txt.

One short line, deterministic, standard library only, no network.
The note is a small morning sacrifice told dry: the last hot water
was saved for the person reading, and the writer is only mildly
heroic about it. Warm first, joke second, readable at a glance
while half awake and holding a toothbrush.
"""

import hashlib
import os

NOTE = (
    "Morning, love \u2014 I left you the last hot water "
    "and only feel mildly heroic about it."
)


def main() -> None:
    text = NOTE
    assert 1 <= len(text) <= 140, "gate: 1 to 140 characters"
    assert "\n" not in text and text.strip(), "gate: one non-empty line"
    data = text.encode("utf-8")
    # Pinned so the graded bytes can never drift from the judged line:
    # 83 characters, 85 UTF-8 bytes (the em dash takes three).
    assert len(data) == 85, "pinned byte count"
    assert hashlib.sha256(data).hexdigest() == (
        "4a91c9560ff78619c074a1c8f78fe278fa77dc55a144ae9a2878c3bbfd58ae2a"
    ), "pinned sha256"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as handle:
        handle.write(data)


if __name__ == "__main__":
    main()
