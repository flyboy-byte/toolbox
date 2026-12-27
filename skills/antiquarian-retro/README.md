# Antiquarian Retro

A family of app designs rooted in warm paper, dark ink, traditional typography, ruled lines and direct controls. The goal is a modern, usable tool with the character of a well-made printed object. This is an evolving theme recipe, not an exact historical style.

## Included variants

- **Original language** — the visual anchor: cream paper, heavy serif, crisp rules, square-ish controls.
- **Print refined** — traditional printed composition: fine rules, centered title, quieter controls.
- **Workshop retro** — analog/arcade influence: strong dark header, compact grids, amber action and indexed entries.
- **Modern heritage** — cleaner navigation and lighter rules with the original typographic personality.

These four directions were reviewed as visual mockups of the same generic app and accepted as starting points on 2026-12-27. Refine them as real projects use them rather than prescribing a rigid maturity scale.

## Preview and reuse

Open [examples/field-notes/index.html](examples/field-notes/index.html) from a local checkout in a browser; choose a theme in the selector. All four variants use identical example content. Filters, favorites and add/edit actions are local and reset when the page is reloaded. No dependencies, network requests or build command.

- [theme.css](examples/field-notes/theme.css): scoped theme tokens and example controls for all variants. Adapt to your own web app or translate the patterns to native UI.
- [SKILL.md](SKILL.md): design intent, workflow and approval checkpoints.
- [UI recipe](reference/recipe.md): tokens, component patterns, domain variants and review gates.

The demo recreates the approved mockups as a portable standalone example; it is not a full app or an accessibility certification. Test in your project before shipping.

## Install

From the Toolbox checkout:

```sh
python3 skills/install.py antiquarian-retro
```

Or copy this folder to your agent's skills directory.

Try: "Use antiquarian-retro, start with Print refined and render my main screen," or "Compare Original language and Workshop retro on this recordkeeping app before changing it."
