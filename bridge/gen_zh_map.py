#!/usr/bin/env python3
"""Generate a compact bridge/zh_map.json from MelvorBase.json + zh_CN.po.

Only exports official Simplified Chinese names actually referenced by game
objects (skills, items, recipes, enemies, quests, constellations, mastery
ranks, areas, dungeons, etc.) — omitting lengthy quest dialogues and UI prose
so the embedded resource stays small (~170 KB instead of 1.2+ MB) and avoids
bundling proprietary narrative text.

Run after an EA game update:
    python knowledge/extract_offline.py
    python knowledge/generate.py
    python bridge/gen_zh_map.py
    .\\bridge\\InstallBridge.ps1 -Rebuild
"""

from __future__ import annotations

import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
DATA_DIR = ROOT / "knowledge" / "data"
BASE_JSON = DATA_DIR / "MelvorBase.json"
PO_PATH = DATA_DIR / "zh_CN.po"
OUT_PATH = HERE / "zh_map.json"

CORE_TERMS = (
    "Woodcutting", "Mining", "Fishing", "Firemaking", "Smithing", "Cooking",
    "Crafting", "Runecrafting", "Fletching", "Farming", "Ranching", "Hunting",
    "Beastcrafting", "Agility", "Herblore", "Thieving", "Astrology",
    "Attack", "Strength", "Defence", "Hitpoints", "Ranged", "Magic",
    "Prayer", "Slayer", "Combat", "Bank", "Shop", "Quests", "Township",
    "Summoning", "Melee", "Stab", "Slash", "Crush", "Block", "Accurate",
    "Powerful", "LongRange", "Offensive", "Defensive",
    "Air", "Water", "Earth", "Fire", "Normal",
)


def parse_po(path: pathlib.Path) -> dict[str, str]:
    """Minimal GNU gettext .po parser mapping English msgid -> zh_CN msgstr."""
    mapping: dict[str, str] = {}
    msgid_parts: list[str] | None = None
    msgstr_parts: list[str] | None = None
    mode: str | None = None

    def flush() -> None:
        nonlocal msgid_parts, msgstr_parts
        if msgid_parts is not None and msgstr_parts is not None:
            k = "".join(msgid_parts)
            v = "".join(msgstr_parts)
            if k and v:
                mapping[k] = v
        msgid_parts = None
        msgstr_parts = None

    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            if not line:
                flush()
                mode = None
            continue
        if line.startswith("msgid "):
            flush()
            mode = "id"
            msgid_parts = [json.loads(line[6:])]
            msgstr_parts = None
        elif line.startswith("msgid_plural "):
            mode = "ignore"
        elif line.startswith("msgstr "):
            mode = "str"
            msgstr_parts = [json.loads(line[7:])]
        elif line.startswith("msgstr[0] "):
            mode = "str"
            msgstr_parts = [json.loads(line[10:])]
        elif line.startswith("msgstr["):
            mode = "ignore"
        elif line.startswith('"') and mode in ("id", "str"):
            s = json.loads(line)
            if mode == "id" and msgid_parts is not None:
                msgid_parts.append(s)
            elif mode == "str" and msgstr_parts is not None:
                msgstr_parts.append(s)

    flush()
    return mapping


def collect_needed_keys(base_data: dict) -> set[str]:
    """Collect English display names and core skill/entity terms from MelvorBase.json."""
    needed: set[str] = set(CORE_TERMS)
    for arr in (base_data.get("Objects") or {}).values():
        if not isinstance(arr, list):
            continue
        for obj in arr:
            if not isinstance(obj, dict):
                continue
            dn = obj.get("DisplayName")
            if isinstance(dn, str) and dn:
                needed.add(dn)
            elif isinstance(dn, dict):
                for key in ("Singular", "Plural", "Message", "Text"):
                    val = dn.get(key)
                    if isinstance(val, str) and val:
                        needed.add(val)
            nm = obj.get("Name")
            if isinstance(nm, str) and nm:
                needed.add(nm)
    return needed


def main() -> int:
    if not PO_PATH.is_file():
        print(f"ERROR: zh_CN.po not found at {PO_PATH}; run knowledge/extract_offline.py first.", file=sys.stderr)
        return 1
    if not BASE_JSON.is_file():
        print(f"ERROR: MelvorBase.json not found at {BASE_JSON}; run knowledge/extract_offline.py first.", file=sys.stderr)
        return 1

    full_map = parse_po(PO_PATH)
    base_data = json.loads(BASE_JSON.read_text(encoding="utf-8"))
    needed = collect_needed_keys(base_data)

    # Keep only entries actually needed by game objects and drop identity mappings (e.g. "A1" -> "A1")
    filtered = {
        k: full_map[k]
        for k in sorted(needed)
        if k in full_map and full_map[k] != k
    }
    payload = json.dumps(filtered, ensure_ascii=False, separators=(",", ":"))
    OUT_PATH.write_text(payload, encoding="utf-8")
    size_kb = len(payload.encode("utf-8")) / 1024
    print(f"Wrote {len(filtered):,} entries ({size_kb:.1f} KB, filtered from {len(full_map):,}) -> {OUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
