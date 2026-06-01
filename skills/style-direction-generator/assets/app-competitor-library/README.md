# App Competitor Library

This folder is the built-in starter asset library for `style-direction-generator`.

## What is included

- `catalog.json`: machine-readable starter index.
- `apps/*.md`: human-readable competitor cards.
- `style-directions/*.md`: reusable visual direction presets.
- `reference-board.html`: static board for browsing the starter references.

## How to extend

1. Create a new app card in `apps/<slug>.md`.
2. Add the same slug to `catalog.json`.
3. If useful, add a card to `reference-board.html`.
4. Keep raw screenshots in the project workspace, not inside this skill.

For Qimai ranking imports, use:

```bash
python3 scripts/ingest_qimai_ranking.py --input /absolute/path/to/qimai-ranking.csv --enrich-itunes --country us --limit 20
```

## Important

Built-in cards are starter analysis notes. Before making final design decisions, verify the latest product screenshots or user-provided references.
