# ADR 0002: Both languages live in one inline dictionary, English by default

- Status: Accepted
- Date: 2026-12-13 (`71a08ec`)

## Context

The page is bilingual, English and Spanish (README, "Two languages"). It has no server and no build, so translation has to happen in the browser ([ADR 0001](0001-one-html-file-no-build.md)).

## Decision

`index.html` holds a `DICT` object with an `en` and an `es` table. Elements carry `data-i18n` (text), `data-i18n-html` (markup, used where the copy contains a link or `<kbd>`) or `data-i18n-aria` (accessible name; for `<img>` also the `alt`), and `applyLang` rewrites them. The text written in the HTML is the English copy. `T(key)` falls back to the English entry and then to the key itself, so a missing Spanish string shows English instead of nothing.

The language is chosen in this order: a valid `?lang=` in the URL, then a choice saved in `localStorage` under `lang`, then English. A comment in the script states it: "English unless ?lang= or a saved choice (never browser detection)". Clicking `EN | ES` saves the choice and writes it to the URL with `history.replaceState`. `applyLang` also sets `<html lang>`, `document.title` and the meta description, and then rebuilds the slides, because translated text changes how much fits on a screen ([ADR 0003](0003-slides-built-at-runtime-to-fit-one-screen.md)).

## Consequences

- A translation is a change to one object in one file, and both languages ship in the same download.
- Nothing is detected from the browser, so a Spanish-language browser still opens in English until the visitor chooses.
- The `localStorage` and `history` calls are wrapped in `try/catch`, so a browser that blocks them still works, without remembering the choice.
- Each language is a separate copy of every string: the two tables have to be kept in step by hand, and nothing checks that they have the same keys.

## Alternatives considered

Not recorded.
