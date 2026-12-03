"""One emoji for your wallet today: a melting face.

The wallet is melting in real time -- value dripping away while you watch,
and the face watching it melt is melting too. It is the funniest and most
painfully accurate wallet mood there is, and every trader reads it at a
glance. Exactly one emoji, nothing else.
"""
import os

EMOJI = "\U0001FAE0"  # U+1FAE0 MELTING FACE

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
