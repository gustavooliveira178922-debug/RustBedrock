#!/usr/bin/env python3
"""Apply verified Rust 1.101 compile fixes to the archived 0.3.0 source tree."""
from pathlib import Path
import sys

if len(sys.argv) != 2:
    raise SystemExit("usage: patch_bedrock_rs.py <extracted-project-root>")

root = Path(sys.argv[1])

def replace_once(path: Path, old: str, new: str) -> None:
    source = path.read_text(encoding="utf-8")
    if old in source:
        if source.count(old) != 1:
            raise SystemExit(f"expected exactly one occurrence of {old!r} in {path}")
        path.write_text(source.replace(old, new), encoding="utf-8")
    elif new not in source:
        raise SystemExit(f"neither old nor patched source text found in {path}: {old!r}")

gameplay = root / "crates/bedrock-core/src/gameplay.rs"
replace_once(gameplay, "distance_squared(**a)", "distance_squared(*a)")
replace_once(gameplay, "distance_squared(**b)", "distance_squared(*b)")

world = root / "crates/bedrock-core/src/world.rs"
replace_once(
    world,
    "        write_lock(&column).set_block(pos, block)",
    "        let mut guard = write_lock(&column);\n        guard.set_block(pos, block)",
)
print("Applied Bedrock RS 0.3.0 compile fixes.")
