"""One Instant Noodle Pack, One Genius Upgrade — Akun 1 (@walta-exchange).

Writes a single plain-text line to entry.txt: the single best real-world
upgrade that turns a packet of instant noodles into a restaurant-grade bowl.
Stdlib only. Gate: UTF-8 text, 1 to 180 characters, not only whitespace.
"""

import os

ENTRY = (
    "Drop one egg into the last 90 seconds and swirl it into silk ribbons "
    "through the broth. One egg, one pot, six minutes, ramen-shop rich."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
