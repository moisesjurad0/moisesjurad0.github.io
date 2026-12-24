<div align="center">

# moisesjurad0.github.io

**Moises Jurado — Python Engineer | Backend | DevOps**
Personal portfolio: public projects, skills and contact.

[![Live site](https://img.shields.io/badge/live-moisesjurad0.github.io-0b57a4.svg)](https://moisesjurad0.github.io)
[![Static HTML](https://img.shields.io/badge/stack-static%20HTML-brightgreen.svg)](index.html)
[![Zero dependencies](https://img.shields.io/badge/dependencies-0-brightgreen.svg)](index.html)
[![Bilingual](https://img.shields.io/badge/i18n-EN%20%7C%20ES-blue.svg)](index.html)

English | [Español](#español)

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

The slides are rebuilt in the browser each time the window size or the language changes, because translated text changes how much fits. Details in [docs/design.md](docs/design.md).

## Run it

```bash
git clone https://github.com/moisesjurad0/moisesjurad0.github.io.git
cd moisesjurad0.github.io
python -m http.server 8000   # then open http://localhost:8000
```

Or just double-click `index.html`.

## Deploy

GitHub Pages serves the repository root from `main`. The empty `.nojekyll` file tells Pages to skip
Jekyll and publish the files as they are.

## FAQ

**What does it not do?** No analytics, no forms, no manual theme switch and no language detection from the browser: it opens in English until you choose. There are no automated tests or CI in this repository; [docs/design.md](docs/design.md#test-strategy) lists what was checked and what was not.

**When is this the wrong shape?** For content that changes often or grows past a few sections: copy, markup and script share one file, so every edit touches the same place ([ADR 0001](docs/adr/0001-one-html-file-no-build.md)).

## Documentation

- [docs/design.md](docs/design.md): goals, requirements, architecture, failure modes, what was checked
- [docs/adr/](docs/adr/): why it is built this way (0001 to 0006)
- [docs/README.md](docs/README.md): index of the above

## Related

- [cv](https://github.com/moisesjurad0/cv): my résumé, at
  [moisesjurad0.github.io/cv](https://moisesjurad0.github.io/cv/).
- [design-and-ship](https://github.com/moisesjurad0/design-and-ship): measure first, get a GO, then execute in one batch.
- [panoptic-board](https://github.com/moisesjurad0/panoptic-board): one page for the person who runs many AI agents.

---

## Español

Portafolio personal de **Moises Jurado — Python Engineer | Backend | DevOps**. Es un único archivo HTML
(más una foto), bilingüe (EN | ES), sin dependencias ni paso de compilación. Para verlo en local:
`python -m http.server 8000` y abrir `http://localhost:8000`. Mi CV en línea está en
[moisesjurad0.github.io/cv](https://moisesjurad0.github.io/cv/).
