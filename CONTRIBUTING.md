# Contributing

This is a personal portfolio, so the most useful contribution is a **bug report**: a slide that does not fit a screen, a broken link, a wrong translation.

## Ways to contribute

- **Bug reports**: say the browser, the window size and the language (EN or ES).
- **Translation fixes**: all copy lives in one dictionary in `index.html` ([ADR 0002](docs/adr/0002-inline-i18n-dictionary-english-default.md)).
- **Accessibility fixes**: keyboard flow, focus states, contrast.

## Ground rules

1. **One file, no build.** `index.html` keeps its inline CSS and JS ([ADR 0001](docs/adr/0001-one-html-file-no-build.md)).
2. **No third-party requests.** No CDN, font host or analytics.
3. **Every slide fits one screen**, on desktop and on a phone, in both languages ([ADR 0003](docs/adr/0003-slides-built-at-runtime-to-fit-one-screen.md)).
4. English is the primary language of the code and docs.

## Development

```bash
python -m http.server 8000   # then open http://localhost:8000
```

There are no automated tests; [docs/design/overview.md](docs/design/overview.md#test-strategy) lists what was checked by hand and what was not.

## Pull requests

- Use [conventional commits](https://www.conventionalcommits.org/) (`feat:`, `fix:`, `docs:`, `chore:`).
- One focused change per PR. Update `CHANGELOG.md` under `[Unreleased]`.
- Fill in the PR template.

By contributing you agree to follow the [Code of Conduct](CODE_OF_CONDUCT.md). The repository has no licence file yet, so there is no licence to agree to: ask before sending anything large.
