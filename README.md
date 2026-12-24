<div align="center">

<img src="docs/logo.svg" width="96" alt="moisesjurad0.github.io mark">

# moisesjurad0.github.io

**Portfolio of Moises Jurado: Python Engineer | Backend | DevOps.**
Public projects, skills and contact, in one HTML file.

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Static HTML](https://img.shields.io/badge/stack-static%20HTML-brightgreen.svg)](index.html)
[![Zero dependencies](https://img.shields.io/badge/dependencies-0-brightgreen.svg)](index.html)
[![Live site](https://img.shields.io/badge/live-moisesjurad0.github.io-0b57a4.svg)](https://moisesjurad0.github.io)
[![Links](https://github.com/moisesjurad0/moisesjurad0.github.io/actions/workflows/links.yml/badge.svg)](https://github.com/moisesjurad0/moisesjurad0.github.io/actions/workflows/links.yml)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

English | [Español](README.es.md)

<a href="docs/screenshot-home.png"><img src="docs/screenshot-home.png" alt="Home slide of the portfolio: the headline «I take a system from idea to operation, end to end», a short introduction and the navigation deck" width="100%"></a>

</div>

---

## Why

A portfolio is read in a minute, on whatever screen the reader has. This one is built around that: four sections as a deck, every slide sized to fit one screen (a section that does not fit is split into more slides), and no request to any third party, so it opens the same from a server or from disk.

> The page is one file you can read in a sitting. The reasons for each choice are in [docs/adr](docs/adr/).

## What it is

A horizontal deck with four sections: home, projects, skills and contact. It is a **single HTML file**
(plus one photo) that you can read, fork and host anywhere.

| | |
|---|---|
| **One file** | `index.html` with inline CSS and JS. No build step, no framework, no CDN. |
| **Two languages** | English by default, Spanish with the `EN \| ES` toggle. All copy lives in one dictionary. |
| **Nothing scrolls** | Every slide fits one screen on desktop and mobile. A section that does not fit is split into more slides. |
| **Deck navigation** | Mouse wheel (one gesture, one slide), arrow keys, dots, or swipe. Respects `prefers-reduced-motion`. |
| **Light and dark** | Follows the system theme (`prefers-color-scheme`). There is no manual toggle. |
| **Accessible** | Skip link, landmarks, focus states, keyboard-only flow. |

## How it works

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

The slides are rebuilt in the browser each time the window size or the language changes, because translated text changes how much fits. Details in [docs/design/overview.md](docs/design/overview.md).

## Quick start

```bash
git clone https://github.com/moisesjurad0/moisesjurad0.github.io.git
cd moisesjurad0.github.io
python -m http.server 8000   # then open http://localhost:8000
```

Or just double-click `index.html`.

### Deploy

GitHub Pages serves the repository root from `main`. The empty `.nojekyll` file tells Pages to skip
Jekyll and publish the files as they are.

## FAQ

**What does it not do?** No analytics, no forms, no manual theme switch and no language detection from the browser: it opens in English until you choose. There are no automated tests or CI in this repository; [docs/design/overview.md](docs/design/overview.md#test-strategy) lists what was checked and what was not.

**Does it call or collect anything?** No. The page loads no script, font or image from another site and has no analytics or forms; its links to LinkedIn, GitHub and the CV only open when you click them.

**When is this the wrong shape?** For content that changes often or grows past a few sections: copy, markup and script share one file, so every edit touches the same place ([ADR 0001](docs/adr/0001-one-html-file-no-build.md)).

## Documentation

- [docs/design/overview.md](docs/design/overview.md): goals, requirements, architecture, failure modes, what was checked
- [docs/adr/](docs/adr/): why it is built this way (0001 to 0006)
- [docs/README.md](docs/README.md): index of the above
- [CONTRIBUTING](CONTRIBUTING.md) · [SECURITY](SECURITY.md) · [CHANGELOG](CHANGELOG.md)

## Contributing

Bug reports and translation fixes are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). CI fails on any broken internal link, anchor or image (`tools/check_links.py`).

## About the author

**Moises Jurado** is a Python Engineer focused on backend and DevOps. This page is where his public projects, skills and contact live.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-moisesjurad0-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/moisesjurad0/)
[![Credly](https://img.shields.io/badge/Credly-certifications-FF6B00?logo=credly&logoColor=white)](https://www.credly.com/users/moisesjurad0)
[![GitHub](https://img.shields.io/badge/GitHub-moisesjurad0-181717?logo=github&logoColor=white)](https://github.com/moisesjurad0)

**Also by the same author:** [design-and-ship](https://github.com/moisesjurad0/design-and-ship) · [panoptic-board](https://github.com/moisesjurad0/panoptic-board) · [cv](https://github.com/moisesjurad0/cv) (online at [moisesjurad0.github.io/cv](https://moisesjurad0.github.io/cv/))

## License

[MIT](LICENSE) © Moises Jurado
