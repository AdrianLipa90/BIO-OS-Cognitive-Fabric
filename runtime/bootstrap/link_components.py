#!/usr/bin/env python3
"""Create local component symlinks from STACK_MANIFEST.json.

The manifest is authoritative. Links are disposable local projections.
No repository is cloned, fetched, modified or updated by this tool.
"""
from __future__ import annotations
import argparse
import json
import os
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--workspace-root", type=Path, required=True,
                        help="Directory containing sibling component checkouts")
    parser.add_argument("--repo-root", type=Path,
                        default=Path(__file__).resolve().parents[2])
    parser.add_argument("--replace-links", action="store_true",
                        help="Replace existing symlinks only; real paths are never removed")
    args = parser.parse_args()

    repo_root = args.repo_root.resolve()
    manifest = json.loads((repo_root / "STACK_MANIFEST.json").read_text(encoding="utf-8"))
    out = repo_root / "components"
    out.mkdir(parents=True, exist_ok=True)

    for component_id, spec in manifest["components"].items():
        source = (args.workspace_root / spec["local_name"]).resolve()
        target = out / component_id
        if not source.exists():
            raise FileNotFoundError(f"{component_id}: missing checkout {source}")
        if target.is_symlink():
            if not args.replace_links:
                raise FileExistsError(f"{target} already exists; use --replace-links")
            target.unlink()
        elif target.exists():
            raise FileExistsError(f"refusing to replace real path: {target}")
        relative = Path(os.path.relpath(source, start=out))
        target.symlink_to(relative, target_is_directory=True)
        print(f"{component_id}: {target} -> {relative}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
