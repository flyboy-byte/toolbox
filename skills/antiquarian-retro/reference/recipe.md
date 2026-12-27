# UI recipe

Use this as a starting point, not a universal mandatory theme. The four approved preview variants are the reference; this recipe supports adapting them to a real app rather than freezing every measurement.

## Tokens: example Paper & Ink

| Role | Example | Purpose |
|---|---|---|
| paper | #FBF5E6 | Main surface |
| ink | #2A2118 | Text and primary action fill |
| secondary ink | #5A4C3A | Supporting text |
| rule | #BBA77F | Nonessential separators, not the sole control boundary |
| accent | #8C2F1B | Editorial emphasis, meaningful accents |
| subdued surface | #EFE6CC | Selected region or grouping when necessary |
| strong boundary | #5A4C3A | Identify outlined interactive controls |
| danger | #A02818 | Error/destructive action; also use wording/icon |

Night example: background #1B1611, ink #E8DCC3, secondary #B5A586, rule #574A36, accent #D98A6C. Verify contrast for each actual foreground/background pair; rules may be intentionally low contrast if purely decorative. Use brighter boundaries for interactive elements. Keep domain colors (e.g., real-world tag colors or signal states) distinct from theme accents. Other valid families: vellum, cool blueprint, forest, mustard, neutral white. Avoid forcing warm paper in every domain.

Use semantic names rather than literal colors in screens. Let user/system theme choices override defaults where appropriate.

## Approved visual family

| Variant | Paper | Ink | Accent | Composition |
|---|---|---|---|---|
| Original language | #FBF5E6 | #2A2118 | #8C2F1B | Double rule, filled/outlined tabs, ruled entries |
| Print refined | #F3E8D2 | #272218 | #883C2D | Centered title, quieter tabs, italic secondary type |
| Workshop retro | #E9DFC7 | #302C23 | #7D381F | Dark masthead, amber key, segmented navigation, indexed rows |
| Modern heritage | #F7F3E9 | #28241D | #814B34 | Restrained radius, serif titles and sans controls, lighter rules |

Open [the Field Notes example](../examples/field-notes/index.html) locally and change the theme selector. The shared [theme stylesheet](../examples/field-notes/theme.css) contains concrete tokens and components for all four variants; it is deliberately scoped to the example's app container. Use the example as a visual starting template, not a drop-in production framework. For native stacks, recreate the color roles and component treatments. For web, adapt the stylesheet to your own markup and test it.

## Typography and rhythm

- Use a legible, licensed serif for long reading and traditional page titles; e.g., system serif or a suitable bundled open font. Mix in a neutral sans for compact controls or metadata in more modern levels. Use monospace/tabular figures selectively for aligned numeric data, not all prose. Test actual metrics across platforms.
- Starting mobile sizes (sp or equivalent with text scaling): title 26–34, section 14–18, body 16–20, immersive reader 18–24 with 1.45–1.65 line height. Use smaller metadata only if legible and noncritical. Caps only for short section labels, not paragraphs or most buttons.
- Reading columns: roughly 45–75 characters per line on wider layouts; adapt to narrow screens. Keep the text column calm and let navigation recede. Avoid overly narrow columns and token-sized text.
- Use a 4/8 spacing rhythm: 8 between related items, 16–24 outer page margins, 24–32 between unrelated sections; adapt to density and large type. Align the outer edges of heading, body, tables and controls. Use a single rule between rows and optionally a double rule to mark a page/major section.
- Corners: 0–4px/dp for ledger/arcade; 4–8 for heritage modern; selective larger radius only when appropriate. Shape conveys function, not novelty.
- Ink-filled and outlined controls are siblings: same geometry, weight, alignment, states. Start with 1–2px/dp outlines.

## Components

**Page:** one clear title or title/action row, then a rule if helpful; no stacked page title plus redundant subheading. Allow breathing room in reading experiences and a clear scan path in transactional screens.

**Navigation:** make the most common destinations easy to reach. Use a compact text tab bar, understated sidebar, native back, or bottom bar as warranted. Do not compose every navigation choice as a heavy bordered button. Give selected state text/shape/fill, not color alone.

**List/ledger:** a full-width surface divided by rules; use aligned columns for comparable values and chevrons only where useful. Keep row-level actions obvious; expose key details, not everything. Group by meaningful domain headings; use cards only for distinct entities or actions.

**Form:** persistent labels, plain words, explicit current values, appropriate input types, visible focus/error, and an accessible save/cancel path. Keep repeated entry fast. Group with headings/rules; avoid boxing each label in another decorative container.

**Reading:** prioritize text, typographic measure and references. Use limited, contextual controls for marking/copying, clear chapter navigation, and unobtrusive progress. Do not frame each paragraph or verse as a separate card.

**Data/instrument:** aligned tabular numbers; deliberate readout hierarchy, labeled units, compact groups with shared edges. Use a muted active-state fill and clear controls. Avoid faux gauges unless they genuinely communicate value.

**Feedback:** meaningful pressed, focus, hover, selected, disabled, loading, empty, success, and error states. Alerts use short plain text plus meaningful icon or label. Use a short animation only where it explains change; no ornamental motion.

## Same grammar, different interpretations

| Product | Older treatment | Middle treatment | More modern treatment |
|---|---|---|---|
| Reader | Letterpress title, single reading column, quiet margins, red reference numbers and a thin rule | Printed-page layout with compact outlined navigation and contextual actions | Editorial split view, clean tabs, adjustable reading width, serif content and sans controls |
| Field records | Ruled book rows, bold readable tag/date, clear primary save | Structured ledger with quick-entry controls, aligned family/status information and real tag colors | Responsive pane/table, filters, keyboard shortcuts, still using print-like typography and rules |
| Instrument/utility | Printed scale and numeric readout, simple labeled toggles | Analog arcade grid, tabular digits, solid active keys, restrained signal color | Compact dashboard with modern adaptive panels but the same typography/ink and crisp boundaries |

Good retro is not a fixed historical year. Do not add faux leather, antique paper image backgrounds, brass ornamentation, blackletter headings, pixel fonts or CRT effects simply to reach a target level. A requested accent can be tested in isolation.

## Review gates

Score each dimension 0 (fails), 1 (uneven), 2 (consistent), with concrete screenshot or interaction evidence. Never substitute total score for fixing an accessibility failure.

- Identity: still distinctive in grayscale? If not, improve composition.
- Hierarchy: primary task immediately visible; no unrelated competing controls.
- Typography: clear roles, readable measure, aligned numeric data, no clipped text.
- Consistency: semantic tokens and reusable components; coherent selected and error states.
- Usability: real task completion, focus/keyboard/touch, accessible labels and status cues.
- Restraint: no redundant UI, arbitrary decorative aging or generic theme defaults.
- Adaptation: smallest viewport, wide viewport where used, large text, supported theme variants.

Check text contrast against actual surfaces (4.5:1 for ordinary text, 3:1 for large text; 3:1 for required UI boundaries and focus indicators against adjacent colors). Aim for 48dp mobile touch targets or larger; use 56–64dp for field work or frequent entry. Desktop controls may be more compact while remaining accessible. Keep spacing responsive and check OS scaling.

For a redesign, capture representative before/after screens at matching sizes and states. For a new app, render realistic long labels, empty lists, maximum-width data, errors and typical content. Verify both a happy path and a failure/recovery path. If screenshots or execution are unavailable, state that the audit is source-only and leave a specific visual verification step.

## Deliverable

For a new project, implement a concise local design document plus token/component layer. For an existing project, update its own design guidance and existing theme abstractions rather than importing a parallel system. Include only changes needed for the requested scope. Leave the user with chosen variant, core grammar, tested screens/states, and known limitations.
