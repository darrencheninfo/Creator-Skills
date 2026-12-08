#!/usr/bin/env python3
"""Initialize a new First Principles Loop episode workspace from skill templates."""

import argparse
import os
import re
import shutil
from pathlib import Path


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug or "untitled-episode"


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Scaffold a new First Principles Loop episode directory."
    )
    parser.add_argument("episode_num", help="Episode number, e.g., 01 or 02")
    parser.add_argument("title", help="Episode working title or subject")
    parser.add_argument(
        "--out-dir",
        default="episodes",
        help="Parent output directory for episodes (default: ./episodes)",
    )
    args = parser.parse_args()

    skill_root = Path(__file__).resolve().parent.parent
    assets_dir = skill_root / "assets"

    ep_num = args.episode_num.zfill(2)
    ep_slug = f"ep{ep_num}-{slugify(args.title)}"
    target_dir = Path(args.out_dir) / ep_slug
    target_dir.mkdir(parents=True, exist_ok=True)

    file_map = {
        "episode-outline-template.md": f"{ep_slug}-outline.md",
        "storyboard-script-template.md": f"{ep_slug}-script.md",
        "audit-checklist-template.md": f"{ep_slug}-checklist.md",
    }

    for src_name, dst_name in file_map.items():
        src_path = assets_dir / src_name
        dst_path = target_dir / dst_name
        if not src_path.exists():
            raise FileNotFoundError(f"Missing template: {src_path}")
        if not dst_path.exists():
            content = src_path.read_text(encoding="utf-8")
            content = content.replace("epXX", f"ep{ep_num}").replace(
                "[Subject]", args.title
            )
            dst_path.write_text(content, encoding="utf-8")

    # Create standard media subdirectories
    for sub in ("audio", "diagrams", "b-roll"):
        (target_dir / sub).mkdir(exist_ok=True)

    print(f"Created episode workspace: {target_dir}")
    for f in sorted(target_dir.iterdir()):
        print(f"  - {f.name}")


if __name__ == "__main__":
    main()
