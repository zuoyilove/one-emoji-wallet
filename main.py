# One emoji for your wallet today: a melting face.
# The wallet is melting in real time -- value dripping away while you watch,
# and the face watching it melt is melting too. It is the funniest and most
# painfully accurate wallet mood there is, and every trader reads it at a
# glance. Exactly one emoji, nothing else.
import os

EMOJI = "\U0001FAE0"  # U+1FAE0 MELTING FACE

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

os.makedirs(OUTPUT_DIR, exist_ok=True)
with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(EMOJI)
