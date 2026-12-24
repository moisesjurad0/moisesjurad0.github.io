# Portfolio: design overview

Every claim below points to the file or commit that shows it. Where the repository does not record a reason, this document says what the code does and leaves the reason out.

## Goals

- Show the author's public projects, skills and contact details in one short, readable pass (README, "What it is").
- Run from one file with no build step and no third-party requests ([ADR 0001](../adr/0001-one-html-file-no-build.md)).
- Be available in English and Spanish ([ADR 0002](../adr/0002-inline-i18n-dictionary-english-default.md)).
- Fit every slide on one screen, on desktop and phone ([ADR 0003](../adr/0003-slides-built-at-runtime-to-fit-one-screen.md)).

## Non-goals

- A manual theme switch ([ADR 0005](../adr/0005-theme-follows-the-system.md)).
- Language detection from the browser (`index.html`, comment above `initial`).
- Analytics, forms or any server-side behavior: the file contains none.
- Hosting the CV: it is a separate site; this repository only redirects old paths to it ([ADR 0006](../adr/0006-cv-moved-redirect-stubs.md)).

## Requirements

| # | Requirement | Where it is done | Checked |
| --- | --- | --- | --- |
| R1 | The page is one HTML file with inline CSS and JS and requests nothing from another host to render | `index.html` (no `<link>`, `<script src>`, `@import` or `url(`) | `grep` count of 0, run 2026-12-23 |
| R2 | English by default; `?lang=` and a saved choice override it; a missing Spanish string falls back to English | `DICT`, `T()`, `initial` in `index.html` | by reading; no test |
| R3 | No slide scrolls when JavaScript runs | `layout()`, `fit()`, `.js section.slide{overflow:hidden}` | slide counts below |
| R4 | One wheel gesture moves one slide; a new input interrupts the animation | `wheel` listener, `glide()`, `goTo()` | by reading; no test |
| R5 | The page is usable by keyboard | skip link, `Arrow`/`PageUp`/`PageDown`/`Home`/`End` handler, `:focus-visible` styles, `aria-label` on slides, dots and buttons | by reading; no test |
| R6 | Colors follow the system theme; motion respects `prefers-reduced-motion` | `@media (prefers-color-scheme: dark)`, `@media (prefers-reduced-motion: reduce)`, `reduce.matches` in `goTo` | by reading; no test |
| R7 | Old `/online-cv` paths reach the CV | `online-cv/**/index.html` | by reading; the redirect target was not requested in this check |

## Architecture

```mermaid
flowchart LR
    A[index.html loads] --> B[read ?lang= or saved choice, default en]
    B --> C[applyLang: fill every data-i18n node]
    C --> D[layout: rebuild slides from the authored sections]
    D --> E[goTo: dots, counter, nav, hash]
    F[wheel / keys / swipe / dots / nav links] --> E
    G[resize] --> D
    C -. language change .-> D
```

There is one script in an immediately-invoked function. Its parts, in file order: the `DICT` dictionary, the menu toggle, the deck (`layout`, `update`, `goTo`, `glide`), the wheel and key handlers, `applyLang` and the initial state. The markup has four sections, `#inicio`, `#proyectos`, `#habilidades` and `#contacto` (the ids are Spanish, the copy is in `DICT`). `#proyectos` and `#habilidades` contain `.group > .flow` blocks that `layout()` may spread over several slides. The deck itself is a flex row with `overflow-x:auto` and `scroll-snap-type:x mandatory`.

## Data model

There is no data store. The page keeps two things:

- `localStorage["lang"]`: `en` or `es`, written only when the visitor clicks the toggle or arrives with `?lang=`.
- The URL: `?lang=` and a `#hash` that `update()` writes with `history.replaceState` to the current slide (or block, such as `#caso-panoptic`).

## Interfaces

- URL: `/`, `/?lang=es`, `/#proyectos`, `/#caso-ship`.
- Keys: `ArrowRight`/`PageDown` next, `ArrowLeft`/`PageUp` previous, `Home`, `End`. Ignored with Alt, Ctrl or Meta held and inside form fields.
- Pointer: wheel, swipe (`touch-action: pan-x` on the deck), the dots, the previous and next buttons, the top menu.
- Outbound links: the CV, the two project repositories and their workflow pages, GitHub, LinkedIn and Credly profiles, all with `rel="noopener noreferrer"`. They are links the visitor follows; the page requests none of them by itself.

## Failure modes

| What goes wrong | What happens | Evidence |
| --- | --- | --- |
| JavaScript is off | Sections are plain slides that scroll inside the row; the language stays English | the `js` class is added by the first script; `.js` rules gate the no-scroll behavior |
| `localStorage` or `history` is blocked | The page works and does not remember the language or update the hash | `try/catch` in `store`, `load`, `setHash` and `applyLang` |
| A Spanish string is missing | The English string is shown, then the key | `T()` |
| A block is taller than the screen | The slide is scaled down to at most 50 % | `fit()` |
| The window is resized or rotated | Slides are rebuilt, keeping the block that was on screen | `resize` listener, `ref` in `layout()` |
| A deep link names an unknown id | The page stays where it is (on the first slide at load) | `navTo` returns `false`, then `setHash(model[0].id)` |
| The dots do not fit the bar | They are hidden and the counter stays | `dotsEl.hidden = scrollWidth > clientWidth` (commit `43f6ecc`) |

## Test strategy

The repository has no automated tests and no CI workflow. What was run for this document:

- Slides built, counted in headless Chrome 2026-12-23 at commit `bdaf9f1` by dumping the DOM after layout and counting `section.slide`: 8 at 1280x720, 11 at 390x844 and 18 at 844x390, the same for `?lang=en` and `?lang=es`. This shows the layout runs from `file://`; it does not by itself prove that no slide overflows.
- The README commands were run as written (see the README, "Run it").

Not covered by any check: the two dictionaries having the same keys, the wheel thresholds, keyboard flow, the `prefers-reduced-motion` path and overflow in each slide.
