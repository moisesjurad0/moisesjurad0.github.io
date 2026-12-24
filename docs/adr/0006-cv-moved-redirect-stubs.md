# ADR 0006: The CV lives at `/cv`, and the old `/online-cv` paths are redirect stubs

- Status: Accepted
- Date: 2026-12-16 (`56661f0`)

## Context

`56661f0` is titled "serve the CV from /cv and keep /online-cv as a redirect". The page links to the CV at `https://moisesjurad0.github.io/cv/` (home button, skills subtitle, contact card), which is published from a different repository (README, "Related").

## Decision

This repository keeps three small HTML files, `online-cv/index.html`, `online-cv/full/index.html` and `online-cv/detailed/index.html`. Each says "This page moved", declares `<link rel="canonical">` to `/cv/`, `noindex`, a `<meta http-equiv="refresh">` and a script that calls `location.replace` with the target plus the current `location.search` and `location.hash`.

## Consequences

- A link or bookmark to any of the three old paths lands on the new CV page; the script keeps a query string or fragment, the meta refresh alone would not.
- The stubs are the only files besides `index.html` that this repository serves, so the "one file" claim of [ADR 0001](0001-one-html-file-no-build.md) is "one page, plus these redirects".
- Which old links exist outside the repository is not recorded; the stubs cover exactly these three paths.

## Alternatives considered

Not recorded.
