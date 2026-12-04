#!/usr/bin/env python3
"""Copy the finished front page to $MAKEFUN_OUTPUT_DIR (default: current dir)."""
import os
import shutil

src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
os.makedirs(out_dir, exist_ok=True)
dst = os.path.join(out_dir, "entry.png")
shutil.copyfile(src, dst)
print(dst)
