#!/usr/bin/env python3
"""Import UI inspiration references into the style direction library."""

from __future__ import annotations

import argparse
import csv
import hashlib
import html
import json
import re
from pathlib import Path
from typing import Any


ALIASES = {
    "title": ["title", "name", "项目", "标题", "名称"],
    "source": ["source", "site", "来源", "平台"],
    "source_url": ["source_url", "url", "link", "链接", "来源链接"],
    "query": ["query", "search", "keyword", "搜索词", "关键词"],
    "category": ["category", "type", "分类", "类别"],
    "visual_tags": ["visual_tags", "tags", "style_tags", "标签", "风格标签"],
    "image_path": ["image_path", "screenshot_path", "local_path", "本地截图", "截图路径"],
    "image_url": ["image_url", "screenshot_url", "图片链接", "截图链接"],
    "notes": ["notes", "note", "观察", "备注", "说明"],
}


def normalize_header(value: str) -> str:
    return re.sub(r"\s+", " ", str(value).strip().lower())


def canonicalize_row(row: dict[str, Any]) -> dict[str, str]:
    normalized = {normalize_header(k): "" if v is None else str(v).strip() for k, v in row.items()}
    out: dict[str, str] = {}
    for target, aliases in ALIASES.items():
        for alias in aliases:
            key = normalize_header(alias)
            if key in normalized and normalized[key]:
                out[target] = normalized[key]
                break
        out.setdefault(target, "")
    return out


def load_rows(path: Path) -> list[dict[str, str]]:
    if path.suffix.lower() == ".json":
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            data = data.get("items") or data.get("references") or data.get("data") or []
        if not isinstance(data, list):
            raise ValueError("JSON input must be a list or an object with items/references/data.")
        return [canonicalize_row(item) for item in data if isinstance(item, dict)]

    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        sample = handle.read(4096)
        handle.seek(0)
        dialect = csv.Sniffer().sniff(sample, delimiters=",\t;")
        reader = csv.DictReader(handle, dialect=dialect)
        return [canonicalize_row(row) for row in reader]


def slugify(title: str, fallback: str) -> str:
    base = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    if base:
        return base[:72]
    digest = hashlib.sha1(fallback.encode("utf-8")).hexdigest()[:8]
    return f"inspiration-{digest}"


def parse_tags(value: str) -> list[str]:
    parts = re.split(r"[;,，、\n]+", value or "")
    tags: list[str] = []
    for part in parts:
        tag = re.sub(r"\s+", "-", part.strip().lower())
        if tag and tag not in tags:
            tags.append(tag)
    return tags


def infer_tags(row: dict[str, str]) -> list[str]:
    text = " ".join([row.get("title", ""), row.get("category", ""), row.get("notes", ""), row.get("query", "")]).lower()
    tags = parse_tags(row.get("visual_tags", ""))

    def add(tag: str) -> None:
        if tag not in tags:
            tags.append(tag)

    if re.search(r"health|medical|wellness|健康|医疗|营养", text):
        add("health-ui")
    if re.search(r"dashboard|analytics|chart|metric|数据|图表|仪表盘", text):
        add("dashboard")
    if re.search(r"onboarding|guide|intro|引导|启动", text):
        add("onboarding")
    if re.search(r"gradient|渐变", text):
        add("gradient")
    if re.search(r"dark|black|premium|高级|深色", text):
        add("dark-surface")
    if re.search(r"illustration|3d|插图", text):
        add("illustration")
    if re.search(r"glass|blur|frost|玻璃", text):
        add("glassmorphism")
    return tags[:8] or ["style-reference"]


def first_sentence(text: str, max_len: int = 220) -> str:
    clean = re.sub(r"\s+", " ", text or "").strip()
    if not clean:
        return "Style reference imported for manual review."
    if len(clean) <= max_len:
        return clean
    return clean[:max_len].rstrip() + "..."


def markdown_list(items: list[str], fallback: str = "To review") -> str:
    if not items:
        items = [fallback]
    return "\n".join(f"- {item}" for item in items)


def make_card(slug: str, row: dict[str, str], tags: list[str]) -> str:
    title = row.get("title") or slug
    source = row.get("source") or "ui-reference"
    source_url = row.get("source_url") or "To add"
    category = row.get("category") or "UI Inspiration"
    query = row.get("query") or "ui"
    notes = first_sentence(row.get("notes", ""))
    image_refs = [ref for ref in [row.get("image_path", ""), row.get("image_url", "")] if ref]
    return f"""# {title}

## Basic

- Slug: {slug}
- Source: {source}
- Source URL: {source_url}
- Query: {query}
- Category: {category}
- Verification date: imported UI inspiration; verify source before final design decisions

## Style Extraction

- Visual tone: {", ".join(tags)}
- Color signal: To extract from screenshot or project page.
- Layout signal: To extract from screenshot or project page.
- Component signal: To extract from screenshot or project page.
- Asset signal: To extract from screenshot or project page.
- Motion signal: To review if the project includes animation.

## Reference Images

{markdown_list(image_refs, "No local screenshot or image URL recorded")}

## Fit

- Good for: To decide after comparing with product PRD.
- Risk: Inspiration-only reference; do not copy the source composition or assets.

## Notes

{notes}
"""


def make_catalog_entry(slug: str, row: dict[str, str], tags: list[str]) -> dict[str, Any]:
    return {
        "slug": slug,
        "title": row.get("title") or slug,
        "source": row.get("source") or "ui-reference",
        "category": row.get("category") or "UI Inspiration",
        "query": row.get("query") or "ui",
        "visual_tags": tags,
        "card": f"items/{slug}.md",
    }


def load_catalog(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def save_catalog(path: Path, catalog: dict[str, Any]) -> None:
    path.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def append_or_update_catalog(catalog: dict[str, Any], entry: dict[str, Any]) -> None:
    items = catalog.setdefault("items", [])
    for index, existing in enumerate(items):
        if existing.get("slug") == entry["slug"]:
            items[index] = entry
            return
    items.append(entry)


def board_card(entry: dict[str, Any], notes: str) -> str:
    title = html.escape(entry["title"])
    source = html.escape(entry["source"])
    category = html.escape(entry["category"])
    query = html.escape(entry["query"])
    tags = "".join(f'<span class="tag">{html.escape(tag)}</span>' for tag in entry.get("visual_tags", []))
    note = html.escape(first_sentence(notes, 140))
    return f"""
    <article class="card">
      <div>
        <h2>{title}</h2>
        <p class="meta">{source} · {category} · {query}</p>
      </div>
      <div class="tags">{tags}</div>
      <p class="note">{note}</p>
    </article>"""


def update_reference_board(path: Path, entries: list[tuple[dict[str, Any], str]]) -> None:
    if not path.exists() or not entries:
        return
    text = path.read_text(encoding="utf-8")
    marker = "    <!-- INSPIRATION_CARDS_END -->"
    for entry, notes in entries:
        if f"<h2>{html.escape(entry['title'])}</h2>" in text:
            continue
        if marker in text:
            text = text.replace(marker, board_card(entry, notes) + "\n" + marker)
    path.write_text(text, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Import UI inspiration rows into style-direction-generator.")
    parser.add_argument("--input", required=True, help="CSV or JSON inspiration file.")
    parser.add_argument("--library", default="", help="Path to assets/ui-inspiration-library. Defaults to this skill's library.")
    parser.add_argument("--limit", type=int, default=0, help="Maximum rows to import.")
    parser.add_argument("--dry-run", action="store_true", help="Preview imports without writing files.")
    args = parser.parse_args()

    script_dir = Path(__file__).resolve().parent
    skill_dir = script_dir.parent
    library = Path(args.library).resolve() if args.library else skill_dir / "assets" / "ui-inspiration-library"
    items_dir = library / "items"
    raw_dir = library / "raw"
    catalog_path = library / "catalog.json"
    board_path = library / "reference-board.html"

    rows = load_rows(Path(args.input).resolve())
    rows = [row for row in rows if row.get("title") or row.get("source_url") or row.get("notes")]
    if args.limit > 0:
        rows = rows[: args.limit]

    if args.dry_run:
        for row in rows:
            print(f"would import: {row.get('title') or row.get('source_url')}")
        return 0

    items_dir.mkdir(parents=True, exist_ok=True)
    raw_dir.mkdir(parents=True, exist_ok=True)
    catalog = load_catalog(catalog_path)
    board_entries: list[tuple[dict[str, Any], str]] = []

    for row in rows:
        title = row.get("title") or row.get("source_url") or "UI Inspiration"
        fallback = "|".join([title, row.get("source_url", ""), row.get("notes", "")])
        slug = slugify(title, fallback)
        tags = infer_tags(row)
        entry = make_catalog_entry(slug, row, tags)

        card_path = items_dir / f"{slug}.md"
        raw_path = raw_dir / f"{slug}.json"
        card_path.write_text(make_card(slug, row, tags), encoding="utf-8")
        raw_path.write_text(json.dumps({"input": row, "catalog_entry": entry}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        append_or_update_catalog(catalog, entry)
        board_entries.append((entry, row.get("notes", "")))
        print(f"imported: {entry['title']} -> {card_path}")

    save_catalog(catalog_path, catalog)
    update_reference_board(board_path, board_entries)
    print(f"updated catalog: {catalog_path}")
    print(f"updated reference board: {board_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
