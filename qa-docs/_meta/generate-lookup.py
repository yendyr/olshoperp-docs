#!/usr/bin/env python3
"""Rebuild slim agent lookup indexes from manifest.yaml + menu frontmatter.

Outputs (same directory):
  - lookup.tsv
  - alias-index.yaml

Usage (from repo root or this directory):
  python3 docs/qa-docs/_meta/generate-lookup.py

Requires: Python 3.10+ and PyYAML (`pip install pyyaml` if missing).
Does not modify manifest.yaml or menu folders.
"""

from __future__ import annotations

import csv
import re
import sys
from collections import defaultdict
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.stderr.write("PyYAML is required: pip install pyyaml\n")
    sys.exit(1)

META_DIR = Path(__file__).resolve().parent
QA_DOCS_DIR = META_DIR.parent
MANIFEST_PATH = META_DIR / "manifest.yaml"
OVERRIDES_PATH = META_DIR / "lookup-overrides.yaml"
LOOKUP_TSV_PATH = META_DIR / "lookup.tsv"
ALIAS_INDEX_PATH = META_DIR / "alias-index.yaml"

LAYER_FILES = {
    "knowledge-base": "knowledge-base.md",
    "requirement": "requirement.md",
    "technical": "technical.md",
    "user-guide": "user-guide.md",
}

FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.DOTALL)
WS_RE = re.compile(r"\s+")
PUNCT_RE = re.compile(r"[^\w\s&/+-]+", re.UNICODE)
# Single-token phrases that are too generic to route a menu Q&A.
GENERIC_TOKENS = {
    "void",
    "variant",
    "recreate",
    "docs",
    "api",
    "code",
    "report",
    "approval",
    "process",
    "list",
    "setting",
    "settings",
}


def load_yaml(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return data if isinstance(data, dict) else {}


def parse_frontmatter(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(text)
    if not match:
        return {}
    data = yaml.safe_load(match.group(1))
    return data if isinstance(data, dict) else {}


def normalize_alias(value: str) -> str:
    text = value.strip().lower()
    text = text.replace("\u00a0", " ")
    text = WS_RE.sub(" ", text)
    text = text.strip(" .,;:|-")
    return text


def alias_variants(value: str) -> list[str]:
    """Normalized lookup keys. Keep the set small — agents normalize hyphens themselves."""
    raw = normalize_alias(value)
    if not raw:
        return []
    spaced = raw.replace("-", " ")
    spaced = WS_RE.sub(" ", spaced).strip()
    variants = {raw, spaced}
    if "&" in spaced:
        variants.add(WS_RE.sub(" ", spaced.replace("&", " and ")).strip())
        variants.add(WS_RE.sub(" ", spaced.replace("&", " ")).strip())
    cleaned: set[str] = set()
    for item in variants:
        item = item.strip(" ./")
        if not item or len(item) < 2:
            continue
        if " " not in item and item in GENERIC_TOKENS:
            continue
        if item.startswith("etm-") or item.startswith("/"):
            continue
        cleaned.add(item)
    return sorted(cleaned)


def as_alias_list(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, str):
        return [value]
    if isinstance(value, (list, tuple)):
        out: list[str] = []
        for item in value:
            if isinstance(item, str) and item.strip():
                out.append(item.strip())
        return out
    return []


def collect_frontmatter_aliases(menu_dir: Path) -> list[str]:
    aliases: list[str] = []
    for filename in LAYER_FILES.values():
        fm = parse_frontmatter(menu_dir / filename)
        aliases.extend(as_alias_list(fm.get("aliases")))
        name = fm.get("menu_name")
        if isinstance(name, str) and name.strip():
            aliases.append(name.strip())
    return aliases


def has_layer(menu_dir: Path, filename: str, status: str | None) -> str:
    path = menu_dir / filename
    if not path.exists():
        return "no"
    # pending = stub / not written yet
    if (status or "").strip().lower() == "pending":
        return "no"
    return "yes"


def first_route(menu: dict[str, Any]) -> str:
    links = menu.get("menu_links") or []
    if isinstance(links, list) and links:
        route = str(links[0]).strip().lstrip("/")
        return f"/{route}" if route else ""
    return ""


def sanitize_cell(value: str) -> str:
    return WS_RE.sub(" ", (value or "").replace("\t", " ").replace("\n", " ")).strip()


def unique_keep_order(items: list[str]) -> list[str]:
    seen: set[str] = set()
    out: list[str] = []
    for item in items:
        key = normalize_alias(item)
        if not key or key in seen:
            continue
        seen.add(key)
        out.append(item.strip())
    return out


def auto_collision_hint(slugs: list[str], menus: dict[str, dict[str, Any]]) -> str:
    parts: list[str] = []
    for slug in slugs:
        info = menus.get(slug, {})
        module = info.get("module") or "unknown"
        name = info.get("menu_name") or slug
        route = first_route(info)
        desc = (info.get("short_description") or "").rstrip(".")
        bit = f"{module} = {name}"
        if route:
            bit += f" ({route})"
        elif desc:
            bit += f" — {desc}"
        parts.append(bit)
    return ". ".join(parts) + "."


def build_indexes() -> tuple[list[dict[str, str]], dict[str, Any]]:
    manifest = load_yaml(MANIFEST_PATH)
    menus = manifest.get("menus")
    if not isinstance(menus, dict) or not menus:
        raise SystemExit(f"No menus found in {MANIFEST_PATH}")

    overrides = load_yaml(OVERRIDES_PATH)
    extra_aliases = overrides.get("extra_aliases") or {}
    collision_hints = overrides.get("collision_hints") or {}
    if not isinstance(extra_aliases, dict):
        extra_aliases = {}
    if not isinstance(collision_hints, dict):
        collision_hints = {}

    rows: list[dict[str, str]] = []
    alias_to_slugs: dict[str, list[str]] = defaultdict(list)

    for slug, menu in menus.items():
        if not isinstance(menu, dict):
            continue
        menu_dir = QA_DOCS_DIR / (menu.get("path") or slug)
        docs = menu.get("docs") or {}
        menu_name = str(menu.get("menu_name") or slug).strip()
        module = str(menu.get("module") or "").strip()
        one_liner = str(menu.get("short_description") or "").strip()
        ui_route = first_route(menu)

        collected = [menu_name, slug, slug.replace("-", " ")]
        collected.extend(collect_frontmatter_aliases(menu_dir))
        collected.extend(as_alias_list(extra_aliases.get(slug)))

        aliases = unique_keep_order(collected)
        docs_status = {
            layer: (docs.get(layer) or {}).get("status") if isinstance(docs.get(layer), dict) else None
            for layer in LAYER_FILES
        }

        row = {
            "slug": slug,
            "menu_name": sanitize_cell(menu_name),
            "aliases": sanitize_cell("; ".join(aliases)),
            "module": sanitize_cell(module),
            "ui_route": sanitize_cell(ui_route),
            "has_kb": has_layer(menu_dir, "knowledge-base.md", docs_status["knowledge-base"]),
            "has_requirement": has_layer(menu_dir, "requirement.md", docs_status["requirement"]),
            "has_technical": has_layer(menu_dir, "technical.md", docs_status["technical"]),
            "has_user_guide": has_layer(menu_dir, "user-guide.md", docs_status["user-guide"]),
            "one_liner": sanitize_cell(one_liner),
        }
        rows.append(row)

        for alias in aliases:
            for key in alias_variants(alias):
                if slug not in alias_to_slugs[key]:
                    alias_to_slugs[key].append(slug)

    alias_index: dict[str, Any] = {}
    for key in sorted(alias_to_slugs):
        slugs = alias_to_slugs[key]
        hint_entry = collision_hints.get(key) or {}
        if not isinstance(hint_entry, dict):
            hint_entry = {}

        if len(slugs) == 1:
            alias_index[key] = slugs[0]
            continue

        # Keep override-listed slugs first, then remaining matches.
        preferred = list((hint_entry.get("by_slug") or {}).keys()) if hint_entry.get("by_slug") else []
        ordered = [s for s in preferred if s in slugs] + [s for s in slugs if s not in preferred]
        hint = hint_entry.get("hint") or auto_collision_hint(ordered, menus)
        by_slug = hint_entry.get("by_slug") or {
            s: auto_collision_hint([s], menus).rstrip(".") for s in ordered
        }
        alias_index[key] = {
            "slugs": ordered,
            "hint": hint,
            "by_slug": {s: by_slug.get(s, auto_collision_hint([s], menus).rstrip(".")) for s in ordered},
        }

    payload = {
        "version": 1,
        "generated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source": "docs/qa-docs/_meta/manifest.yaml + per-menu frontmatter + lookup-overrides.yaml",
        "regenerate": "python3 docs/qa-docs/_meta/generate-lookup.py",
        "menu_count": len(rows),
        "alias_count": len(alias_index),
        "ambiguous_count": sum(1 for v in alias_index.values() if isinstance(v, dict)),
        "aliases": alias_index,
    }
    return rows, payload


def write_lookup_tsv(rows: list[dict[str, str]]) -> None:
    fieldnames = [
        "slug",
        "menu_name",
        "aliases",
        "module",
        "ui_route",
        "has_kb",
        "has_requirement",
        "has_technical",
        "has_user_guide",
        "one_liner",
    ]
    rows_sorted = sorted(rows, key=lambda r: (r["module"], r["slug"]))
    with LOOKUP_TSV_PATH.open("w", encoding="utf-8", newline="") as handle:
        handle.write("# GENERATED — do not edit. python3 docs/qa-docs/_meta/generate-lookup.py\n")
        writer = csv.DictWriter(
            handle,
            fieldnames=fieldnames,
            delimiter="\t",
            lineterminator="\n",
            quoting=csv.QUOTE_MINIMAL,
        )
        writer.writeheader()
        writer.writerows(rows_sorted)


def write_alias_index(payload: dict[str, Any]) -> None:
    header = (
        "# GENERATED — do not edit by hand.\n"
        "# Regenerate: python3 docs/qa-docs/_meta/generate-lookup.py\n"
        "# Agents (Cursor, Antigravity, others): resolve a user phrase here, then open\n"
        "# docs/qa-docs/{slug}/README.md and ONE layer. Do not read full manifest.yaml for Q&A.\n"
    )
    with ALIAS_INDEX_PATH.open("w", encoding="utf-8") as handle:
        handle.write(header)
        yaml.safe_dump(
            payload,
            handle,
            allow_unicode=True,
            default_flow_style=False,
            sort_keys=False,
            width=100,
        )


def main() -> int:
    rows, payload = build_indexes()
    write_lookup_tsv(rows)
    write_alias_index(payload)

    # Sanity: Purchase Invoice must resolve without reading the 36k-token manifest.
    aliases = payload["aliases"]
    pi = aliases.get("purchase invoice")
    if pi != "accounting-supplier-invoice":
        sys.stderr.write(f"ERROR: 'purchase invoice' resolved to {pi!r}, expected accounting-supplier-invoice\n")
        return 1
    sr = aliases.get("sales return")
    if not isinstance(sr, dict) or set(sr.get("slugs") or []) != {
        "accounting-sales-return",
        "supplychain-sales-returns",
    }:
        sys.stderr.write(f"ERROR: 'sales return' collision missing or unexpected: {sr!r}\n")
        return 1

    print(
        f"Wrote {LOOKUP_TSV_PATH.name} ({payload['menu_count']} menus) and "
        f"{ALIAS_INDEX_PATH.name} ({payload['alias_count']} aliases, "
        f"{payload['ambiguous_count']} ambiguous) on {date.today().isoformat()}."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
