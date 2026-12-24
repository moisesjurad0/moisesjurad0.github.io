# ADR 0005: The theme follows the system and has no toggle

- Status: Accepted
- Date: 2026-12-18 (`947fc63`)

## Context

The first version had a theme button. `947fc63` lists the change in its message: "theme: follow the system only, remove the Theme button; dark background is a neutral near-black".

## Decision

The colors are CSS custom properties on `:root`; a `@media (prefers-color-scheme: dark)` block overrides them, and `<meta name="color-scheme" content="light dark">` tells the browser both exist. A comment in the stylesheet says it: "the theme follows the system only (prefers-color-scheme); dark is a neutral near-black". There is no script that sets or stores a theme. The README says it too: "There is no manual toggle."

## Consequences

- No state to keep and no flash of the wrong theme, because the theme is decided by CSS before any script runs.
- A visitor cannot pick a theme different from their system's.
- The language is the only preference the page remembers ([ADR 0002](0002-inline-i18n-dictionary-english-default.md)).

## Alternatives considered

A manual toggle existed and was removed in `947fc63`. The reason beyond the commit message is not recorded.
