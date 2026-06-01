# CaloCare Component Library Workflow

## File Map

Base directory:

Find the active library root dynamically in the current workspace. Prefer:

1. An existing `component-library/` directory.
2. A directory containing `component-library.html`, `DESIGN.md`, and `references/`.
3. If absent, create `component-library/` inside the most relevant Lanhu export directory for the current task.

Primary files inside the chosen library root:

- `component-library.html`: visual component boards and examples.
- `DESIGN.md`: global design system for later design.md usage.
- `references/components.md`: durable component specs.
- `references/bars.md`: navigation and progress bar specs.
- `references/icons.md`: icon families and generation rules.
- `references/icon-style-directions.md`: icon reference directions.
- `references/radius.md`: corner radius values and use cases.
- `references/grid.md`: grid/layout system.
- `references/component-inventory.md`: status and missing/partial list.
- `tokens.css`, `design-tokens.json`, `components.css`: executable design tokens and reusable CSS.

## Before Editing

Run focused searches:

```bash
rg --files | rg 'component-library/(component-library\.html|DESIGN\.md|references/)'
rg -n "Component Name|class-name|section title" . 
```

Resolve the actual library root first. Then read the nearby HTML/CSS and matching reference docs. If the user provides a screenshot or says "this one", inspect the current browser URL context and the referenced section before editing.

## Editing Sequence

1. Edit the resolved `component-library.html` for visible structure.
2. Update the matching docs:
   - Global rule -> resolved `DESIGN.md`
   - Component behavior -> `references/components.md`
   - Navigation/progress -> `references/bars.md`
   - Icon family -> `references/icons.md`
   - Layout/grid -> `references/grid.md`
   - Status -> `references/component-inventory.md`
3. Remove duplicate preview cards when a detailed component-family board already covers the same meaning.
4. Run a visual check.

## Visual Check

For static preview:

```bash
'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome' --headless=new --disable-gpu --hide-scrollbars --screenshot=/tmp/component-library-check.png --window-size=620,12000 "file://$COMPONENT_LIBRARY_HTML"
```

Set `COMPONENT_LIBRARY_HTML` to the resolved absolute path first. Inspect the screenshot. For long pages, crop with `sips` or capture a taller viewport.

Look for:

- Text overlap or clipped cards.
- Dense two-column component cards in narrow boards.
- Duplicate component entries.
- Page recipes mixed into component-family boards.
- State labels crowding component previews.

## Response Pattern

In the final response, state:

- Which board or component was changed.
- Which files were updated.
- Whether a screenshot or visual check was run.

## Portability

This skill is designed to move between machines.

Portable install rule:

- Place the entire `calocare-component-library` folder under `${CODEX_HOME:-$HOME/.codex}/skills/`.
- Restart or reopen the Codex app if the skill list does not refresh automatically.
- Do not hardcode local usernames, absolute workspace paths, or a single Lanhu project id in the skill contents.

Portable usage rule:

- Always discover the library root from the current workspace.
- If the current workspace has no component library yet, create one near the active Lanhu export instead of assuming a preexisting path.
