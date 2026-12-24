# ADR 0001: The site is one HTML file with no build step

- Status: Accepted
- Date: 2026-12-13 (`71a08ec`)

## Context

The portfolio is hosted on GitHub Pages from the repository root (README, "Deploy"). The README also says it is meant to be something you "can read, fork and host anywhere".

## Decision

The whole page is `index.html`: the styles are in one `<style>` block and the script in one `<script>` block, with no framework and nothing loaded from another host (no `<link>` to a stylesheet, no `<script src>`, no font or CDN request in the file). The only other files the page uses are one photo, `assets/profile.jpg`, and the three redirect stubs under `online-cv/` ([ADR 0006](0006-cv-moved-redirect-stubs.md)). An empty `.nojekyll` file, added in the first commit, tells Pages to publish the files as they are instead of running Jekyll. There is no `package.json`, bundler or CI workflow in the repository.

## Consequences

- Opening `index.html` from disk works, as does any static host. The headless check in [design/overview.md](../design/overview.md#test-strategy) loads it from `file://`.
- Editing the page means editing a single file of about 590 lines in which CSS, markup, copy (the dictionary) and behavior sit together; nothing is split by concern.
- There is no minifier or linter, so nothing in the repository checks the file automatically.

## Alternatives considered

Not recorded.
