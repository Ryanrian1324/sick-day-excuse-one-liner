#!/usr/bin/env python3
"""Entry: The Funniest Sick-Day Excuse (make.fun)."""
import os

ENTRY = "Can't come in — my smart fridge locked me out of the house at 3am demanding I accept its terms of service, and legal says I can't touch it till the cookie banner clears."

out = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
