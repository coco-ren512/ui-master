#!/usr/bin/env python3
"""Import Qimai-style app ranking rows into the app competitor library.

This script intentionally does not scrape Qimai pages. It reads user-provided
CSV/JSON exports or copied ranking tables, optionally enriches rows through
Apple's public iTunes Search / Lookup API, then creates local reference cards.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import html
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any


ALIASES = {
    "rank": ["rank", "ranking", "排名", "榜单排名", "名次"],
    "name": ["app_name", "name", "app", "app 名称", "应用名称", "应用名", "名称", "产品名"],
    "category": ["category", "category_name", "genre", "类别", "分类", "榜单", "榜单分类"],
    "app_store_id": ["app_store_id", "apple_id", "track_id", "appid", "app_id", "应用id", "应用 id", "apple app id"],
    "app_store_url": ["app_store_url", "itunes_url", "track_view_url", "url", "下载链接", "app store", "app_store"],
    "qimai_url": ["qimai_url", "七麦链接", "七麦", "来源链接", "source_url", "source"],
    "notes": ["notes", "note", "备注", "观察", "说明", "人工备注"],
}

FLOW_BY_TONE = {
    "clinical-trust": ["Onboarding", "Home / Today", "Detail / Result", "Settings / Profile"],
    "everyday-coach": ["Onboarding", "Log / Track", "Plan / Recommendation", "Progress / Analytics"],
    "data-rich-progress": ["Dashboard summary", "Chart detail", "Progress / Analytics", "Detail / Result"],
    "playful-wellness": ["Onboarding", "Empty / Error / Loading", "Achievement / badge", "Subscription / Paywall"],
    "premium-performance": ["Dashboard summary", "Chart detail", "Progress / Analytics", "Subscription / Paywall"],
    "calm-editorial": ["Onboarding", "Discover", "Content article", "Subscription / Paywall"],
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
    suffix = path.suffix.lower()
    if suffix == ".json":
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            data = data.get("apps") or data.get("items") or data.get("data") or []
        if not isinstance(data, list):
            raise ValueError("JSON input must be a list or an object with apps/items/data.")
        return [canonicalize_row(item) for item in data if isinstance(item, dict)]

    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        sample = handle.read(4096)
        handle.seek(0)
        dialect = csv.Sniffer().sniff(sample, delimiters=",\t;")
        reader = csv.DictReader(handle, dialect=dialect)
        return [canonicalize_row(row) for row in reader]


def slugify(name: str, fallback: str) -> str:
    base = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    if base:
        return base[:64]
    digest = hashlib.sha1(fallback.encode("utf-8")).hexdigest()[:8]
    return f"app-{digest}"


def extract_app_id(value: str) -> str:
    if not value:
        return ""
    match = re.search(r"id(\d{6,})", value)
    if match:
        return match.group(1)
    match = re.search(r"(\d{6,})", value)
    return match.group(1) if match else ""


def fetch_json(url: str, timeout: int = 12) -> dict[str, Any]:
    request = urllib.request.Request(url, headers={"User-Agent": "style-direction-generator/0.1"})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return json.loads(response.read().decode("utf-8"))


def enrich_itunes(row: dict[str, str], country: str) -> dict[str, Any]:
    app_id = extract_app_id(row.get("app_store_id", "")) or extract_app_id(row.get("app_store_url", ""))
    if app_id:
        url = f"https://itunes.apple.com/lookup?id={urllib.parse.quote(app_id)}&country={urllib.parse.quote(country)}"
    else:
        term = urllib.parse.quote(row.get("name", ""))
        url = f"https://itunes.apple.com/search?term={term}&country={urllib.parse.quote(country)}&entity=software&limit=1"
    data = fetch_json(url)
    results = data.get("results") or []
    return results[0] if results else {}


def infer_category(row: dict[str, str], meta: dict[str, Any]) -> str:
    return row.get("category") or meta.get("primaryGenreName") or "App Reference"


def infer_tones(text: str) -> list[str]:
    text = text.lower()
    tones: list[str] = []

    def add(tag: str) -> None:
        if tag not in tones:
            tones.append(tag)

    if re.search(r"medical|clinic|doctor|hospital|health|symptom|cycle|period|睡眠|健康|医疗|医生|症状|经期", text):
        add("clinical-trust")
    if re.search(r"fitness|workout|sport|run|training|activity|recovery|strain|运动|健身|训练|跑步|恢复", text):
        add("data-rich-progress")
        add("premium-performance")
    if re.search(r"food|diet|nutrition|calorie|meal|weight|protein|饮食|营养|卡路里|减重|体重|餐", text):
        add("everyday-coach")
        add("data-rich-progress")
    if re.search(r"habit|coach|plan|goal|daily|task|习惯|目标|计划|教练|打卡", text):
        add("everyday-coach")
    if re.search(r"meditation|mindful|sleep|calm|relax|mental|冥想|放松|心理|情绪|压力", text):
        add("calm-editorial")
        add("playful-wellness")
    if re.search(r"game|kids|fun|reward|badge|challenge|游戏|儿童|奖励|徽章|挑战", text):
        add("playful-wellness")

    return tones[:3] or ["utility-first"]


def infer_asset_tags(tones: list[str], meta: dict[str, Any]) -> list[str]:
    tags: list[str] = []
    if "clinical-trust" in tones:
        tags.extend(["line-rounded", "symbolic-health"])
    if "data-rich-progress" in tones:
        tags.extend(["data-glyph"])
    if "everyday-coach" in tones:
        tags.extend(["filled-soft"])
    if "playful-wellness" in tones:
        tags.extend(["minimal-spot", "achievement-badge"])
    if "premium-performance" in tones:
        tags.extend(["fitness-action"])
    if meta.get("screenshotUrls"):
        tags.append("reference-images")
    deduped: list[str] = []
    for tag in tags:
        if tag not in deduped:
            deduped.append(tag)
    return deduped[:4] or ["line-rounded"]


def infer_flows(tones: list[str]) -> list[str]:
    flows: list[str] = []
    for tone in tones:
        for flow in FLOW_BY_TONE.get(tone, []):
            if flow not in flows:
                flows.append(flow)
    return flows[:4] or ["Onboarding", "Home / Today", "Search / Discover", "Settings / Profile"]


def first_sentence(text: str, max_len: int = 240) -> str:
    clean = re.sub(r"\s+", " ", text or "").strip()
    if not clean:
        return ""
    if len(clean) <= max_len:
        return clean
    return clean[:max_len].rstrip() + "..."


def markdown_list(items: list[str], fallback: str = "To review") -> str:
    if not items:
        items = [fallback]
    return "\n".join(f"- {item}" for item in items)


def make_card(slug: str, row: dict[str, str], meta: dict[str, Any], country: str) -> str:
    name = meta.get("trackName") or row.get("name") or slug
    category = infer_category(row, meta)
    source_links = [row.get("qimai_url", ""), row.get("app_store_url", "") or meta.get("trackViewUrl", "")]
    source_links = [link for link in source_links if link]
    description = first_sentence(meta.get("description", ""))
    combined = " ".join([name, category, row.get("notes", ""), description])
    tones = infer_tones(combined)
    asset_tags = infer_asset_tags(tones, meta)
    flows = infer_flows(tones)
    screenshot_urls = meta.get("screenshotUrls") or []
    ipad_screenshot_urls = meta.get("ipadScreenshotUrls") or []
    icon_url = meta.get("artworkUrl512") or meta.get("artworkUrl100") or ""

    return f"""# {name}

## Basic

- Slug: {slug}
- Category: {category}
- Platform: iOS
- Ranking: {row.get("rank") or "Unknown"}
- Verification date: imported from Qimai-style ranking; verify screenshots before final decisions
- Country: {country}
- Source links:
{markdown_list(source_links, "Add Qimai / App Store source link")}

## Product Reading

- Positioning: {description or "To review from product page and screenshots."}
- Target user: To review.
- Core job: To review.
- Monetization / conversion moment: To review.

## Useful Flows

{markdown_list(flows)}

## Auto Style Extraction

- Initial visual tone: {", ".join(tones)}
- Likely asset style: {", ".join(asset_tags)}
- Interface density: To confirm from screenshots.
- Confidence: preliminary; based on category, metadata, description, and ranking notes.

## Visual Notes

- Tone: {", ".join(tones)}
- Color: To review from screenshots.
- Typography: To review from screenshots.
- Density: To review from screenshots.
- Shape: To review from screenshots.
- Navigation: To review from screenshots.
- Components: To review from screenshots.

## Asset Notes

- Icon: {icon_url or "To review."}
- Illustration: To review from screenshots.
- Photo: To review from screenshots.
- Empty state: To review from screenshots.
- Badge / achievement: To review from screenshots.

## Reference Images To Review

- iPhone screenshots:
{markdown_list(screenshot_urls[:6], "No public screenshot URL captured")}
- iPad screenshots:
{markdown_list(ipad_screenshot_urls[:4], "No iPad screenshot URL captured")}

## Manual Review Notes

- 

## Reuse Opportunities

1. Review core flow and identify reusable interaction patterns.
2. Extract confirmed visual tone after screenshot review.
3. Map useful components into current product design system.

## Avoid Copying

1. Do not copy brand assets, screenshots, logo, or proprietary illustrations.
2. Do not adopt a style only because the app ranks high.
3. Do not treat auto-inferred tags as final without visual review.
"""


def make_catalog_entry(slug: str, row: dict[str, str], meta: dict[str, Any], country: str) -> dict[str, Any]:
    name = meta.get("trackName") or row.get("name") or slug
    category = infer_category(row, meta)
    description = first_sentence(meta.get("description", ""))
    tones = infer_tones(" ".join([name, category, row.get("notes", ""), description]))
    asset_tags = infer_asset_tags(tones, meta)
    return {
        "slug": slug,
        "name": name,
        "category": category,
        "platform": "iOS",
        "source": "qimai-ranking-import",
        "country": country,
        "rank": row.get("rank") or "",
        "tone_tags": tones,
        "useful_flows": infer_flows(tones),
        "asset_tags": asset_tags,
        "card": f"apps/{slug}.md",
    }


def load_catalog(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def save_catalog(path: Path, catalog: dict[str, Any]) -> None:
    path.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def append_or_update_catalog(catalog: dict[str, Any], entry: dict[str, Any]) -> None:
    apps = catalog.setdefault("apps", [])
    for index, existing in enumerate(apps):
        if existing.get("slug") == entry["slug"]:
            apps[index] = entry
            return
    apps.append(entry)


def board_initials(name: str) -> str:
    parts = re.findall(r"[A-Za-z0-9]+", name)
    if len(parts) >= 2:
        return (parts[0][0] + parts[1][0]).upper()
    if parts:
        return parts[0][:2].upper()
    return "AP"


def board_card(entry: dict[str, Any]) -> str:
    name = html.escape(entry["name"])
    category = html.escape(entry["category"])
    tones = entry.get("tone_tags") or []
    flows = entry.get("useful_flows") or []
    tone_attr = html.escape(" ".join(tones))
    chips = "".join(f'<span class="chip">{html.escape(tag)}</span>' for tag in tones)
    links = "".join(f"<span>{html.escape(flow)}</span>" for flow in flows[:3])
    note = "自动从榜单入库，需结合截图复核颜色、密度、组件和资产风格。"
    return f"""
          <article class="card" data-category="{category}" data-tone="{tone_attr}">
            <div class="card-top"><div><h3>{name}</h3><p class="category">{category}</p></div><div class="mark">{board_initials(entry["name"])}</div></div>
            <div class="chips">{chips}</div>
            <p class="note">{note}</p>
            <div class="links">{links}</div>
          </article>"""


def update_reference_board(path: Path, catalog: dict[str, Any], new_entries: list[dict[str, Any]]) -> None:
    if not path.exists() or not new_entries:
        return
    text = path.read_text(encoding="utf-8")
    for entry in new_entries:
        if f"<h3>{html.escape(entry['name'])}</h3>" in text:
            continue
        marker = "          <!-- APP_CARDS_END -->"
        if marker in text:
            text = text.replace(marker, board_card(entry) + "\n" + marker)
    app_count = len(catalog.get("apps", []))
    text = re.sub(r'id="count">\d+ apps', f'id="count">{app_count} apps', text)
    path.write_text(text, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Import Qimai ranking rows into style-direction-generator.")
    parser.add_argument("--input", required=True, help="CSV or JSON ranking file.")
    parser.add_argument("--library", default="", help="Path to assets/app-competitor-library. Defaults to this skill's library.")
    parser.add_argument("--limit", type=int, default=0, help="Maximum rows to import.")
    parser.add_argument("--country", default="us", help="iTunes country code, e.g. us, gb, ca, au, cn.")
    parser.add_argument("--enrich-itunes", action="store_true", help="Fetch public iTunes metadata by app id or name.")
    parser.add_argument("--dry-run", action="store_true", help="Preview imports without writing files.")
    args = parser.parse_args()

    script_dir = Path(__file__).resolve().parent
    skill_dir = script_dir.parent
    library = Path(args.library).resolve() if args.library else skill_dir / "assets" / "app-competitor-library"
    apps_dir = library / "apps"
    raw_dir = library / "raw"
    catalog_path = library / "catalog.json"
    board_path = library / "reference-board.html"

    rows = load_rows(Path(args.input).resolve())
    rows = [row for row in rows if row.get("name") or row.get("app_store_id") or row.get("app_store_url")]
    if args.limit > 0:
        rows = rows[: args.limit]

    if args.dry_run:
        for row in rows:
            print(f"would import: {row.get('rank') or '-'} {row.get('name') or row.get('app_store_id')}")
        return 0

    apps_dir.mkdir(parents=True, exist_ok=True)
    raw_dir.mkdir(parents=True, exist_ok=True)
    catalog = load_catalog(catalog_path)
    new_entries: list[dict[str, Any]] = []

    for row in rows:
        meta: dict[str, Any] = {}
        if args.enrich_itunes:
            try:
                meta = enrich_itunes(row, args.country)
                time.sleep(0.2)
            except Exception as exc:  # noqa: BLE001
                print(f"warning: iTunes enrichment failed for {row.get('name')}: {exc}", file=sys.stderr)

        name = meta.get("trackName") or row.get("name") or row.get("app_store_id") or "app"
        fallback = "|".join([name, row.get("app_store_id", ""), row.get("app_store_url", "")])
        slug = slugify(name, fallback)
        entry = make_catalog_entry(slug, row, meta, args.country)

        card_path = apps_dir / f"{slug}.md"
        card_path.write_text(make_card(slug, row, meta, args.country), encoding="utf-8")
        raw_path = raw_dir / f"{slug}.json"
        raw_path.write_text(
            json.dumps({"input": row, "itunes": meta, "catalog_entry": entry}, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        append_or_update_catalog(catalog, entry)
        new_entries.append(entry)
        print(f"imported: {entry['name']} -> {card_path}")

    save_catalog(catalog_path, catalog)
    update_reference_board(board_path, catalog, new_entries)
    print(f"updated catalog: {catalog_path}")
    print(f"updated reference board: {board_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
