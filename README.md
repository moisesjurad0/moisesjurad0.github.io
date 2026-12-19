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
