---
name: antiquarian-retro
description: Design, audit, or refine application interfaces in an Antiquarian Retro style: printed-book, ledger, analog-instrument and restrained arcade influences with modern usability. Use when asked for heritage UI, paper-and-ink app design, antique retro, old-school utilitarian interfaces, a less modern or more modern variation, or to polish an existing app in this visual language.
---

# Antiquarian Retro

## Intent

Make a digital tool feel like a well-made object with a history, not like a contemporary template recolored beige and not like a theatrical antique. Borrow the discipline of letterpress, field books, catalogs, printed manuals, analog instruments and early software: legible type, strong alignment, meaningful ruled divisions, restrained color, direct controls. Borrow arcade clarity and immediacy, not neon, pixels or game decoration by default.

Tone: quiet, grounded, practical, human, assured, slightly nostalgic. More workshop, library and archive than cathedral, castle or luxury boutique. Use plain words. Prefer the confidence of a good printed form to ornamental nostalgia. Age is a quality of composition, not an overlay.

Keep contemporary usability: fast interaction, responsive layout, accessible semantics, meaningful feedback, undo where appropriate, keyboard and touch support, and reliable states. Do not make the interface inefficient to make it look old.

## Approved starting variants

These four variants share the same paper-and-ink foundation. Start from one or combine a few compatible details deliberately, not a wholesale mixture. Compare the same content before choosing. See [the Field Notes demo](examples/field-notes/index.html) and its [reusable CSS](examples/field-notes/theme.css). These are the visual reference for the recipe, not mandatory layouts.

- **Original language:** the anchor. Cream paper, serif words, dark ink, a double title rule, strong outlined/filled tabs, clear ruled entries and square-ish buttons.
- **Print refined:** the more antique variation. Warm vellum, centered book-like title, fine lines, lighter serif titles, italic secondary text, discreet navigation, prominent footer action.
- **Workshop retro:** a practical analog/arcade twist. Dark header, sturdy amber key-like action, joined tabs, ruled shaded section bands, tabular indexing and small, purposeful depth.
- **Modern heritage:** the more contemporary variation. Bright warm paper, restrained radius, clean tabs and mixed serif/sans roles with less visible chrome.

These are a family, not a ranked scale. Preserve the same underlying information and interaction. Make the changes in composition, affordances, typography and rhythm — not just saturation. The demo is an example in CSS/HTML/JavaScript; translate the same semantic tokens and component hierarchy to the target app's own stack. Keep the user in the visual decision loop: present a representative render before choosing or extending variants unless the user already chose one. Refine through actual use.

## Workflow

1. Read the app's design intent, theme tokens, existing components and representative screens. Obtain a render or screenshots when possible. Distinguish observed UI from code-based inference; preserve functionality and distinctive domain-specific visuals.
2. Identify the primary user, task, environment (sunlight, night, desktop, one-handed phone) and reading/entry frequency. State the target variant and desired change in one sentence. If asked to explore, compare distinct variations on the same representative screen before applying broadly; obtain the owner's approval before finalizing a new theme.
3. Design the hierarchy before choosing color: primary action, essential data, supporting context, navigation. Remove redundant button rows, headings, badges and card containers. Give each screen one obvious job, without hiding frequently used actions.
4. Select a palette and type roles; define shared semantic tokens and components. Reuse existing abstractions where sensible. Use a single coherent interaction grammar: filled primary/selected action, outlined secondary, text link for tertiary; keep destructive actions semantically distinct.
5. Build one representative vertical slice including navigation, list/reading screen, edit form, confirmation and empty/error state. Prefer framework-native semantics with custom visuals over reimplementing controls irresponsibly. Do not change data, navigation behavior or product scope without reason.
6. Render light/dark variants if supported, smallest mobile width, normal desktop if relevant, larger text, and representative real-length content. Check contrast, focus, touch hit areas, disabled/pressed/selected/error states, keyboard behavior, text wrapping and clipping. Compare against baseline. Fix the components, not isolated screenshots.
7. Report what improved, what was tested/rendered vs inferred, tradeoffs, and the remaining gaps. Do not call a palette swap a redesign or claim polish without visual evidence.

## Non-negotiables

- Use the surface, typographic hierarchy, spacing and rules as the main design material. Start flat. Only add depth, texture or animation if it conveys a useful affordance or state and fits the chosen variant.
- Avoid generic floating card grids, pill-everything, glass, gratuitous shadows, gradient blobs, oversized hero banners, fake aging, distressed fonts, blackletter body text, and decorative filigree. Avoid arbitrary retro icons or artificial scanlines.
- Use distinct roles for headings, long reading, labels and numerals; align comparable data. Use period-inspired ornaments only if they serve a clear navigational/editorial purpose.
- Maintain accessible contrast and focus; never encode meaning solely in color. Honor system text size, reduced motion and native platform navigation. Use generous targets for frequent actions.
- Keep app personality: a reader is not a herd ledger; an instrument panel is not a book. Share the grammar, not one fixed layout.
- Do not copy a proprietary app skin or trademarked artwork. Derive original components from general design principles.

Use [recipe](reference/recipe.md) for a concrete starting palette, component rules, examples and review gates.
