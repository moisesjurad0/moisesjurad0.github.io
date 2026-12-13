<div align="center">

# moisesjurad0.github.io

**From idea to operation, end to end.**
The personal portfolio of Moisés Jurado: senior developer and architect, Lima, Peru.

[![Live site](https://img.shields.io/badge/live-moisesjurad0.github.io-0b57a4.svg)](https://moisesjurad0.github.io)
[![Static HTML](https://img.shields.io/badge/stack-static%20HTML-brightgreen.svg)](index.html)
[![Zero dependencies](https://img.shields.io/badge/dependencies-0-brightgreen.svg)](index.html)
[![Bilingual](https://img.shields.io/badge/i18n-EN%20%7C%20ES-blue.svg)](index.html)

English | [Español](#español)

<a href="docs/screenshot-home.png"><img src="docs/screenshot-home.png" alt="Home slide of the portfolio: the headline «I take a system from idea to operation, end to end», a slogan picker and the navigation deck" width="100%"></a>

</div>

---

## Why

A portfolio should show the whole path, not a list of logos: idea, architecture, code, infrastructure,
deployment, operation. This site is built as a horizontal deck where every stage has its own evidence,
and it is a **single HTML file** you can read, fork and host anywhere.

## What you get

| | |
|---|---|
| **One file** | `index.html` with inline CSS and JS. No build step, no framework, no CDN. |
| **Two languages** | English by default, Spanish with the `EN \| ES` toggle. All copy lives in one dictionary. |
| **Deck navigation** | Mouse wheel, arrow keys, dots, or swipe. Respects `prefers-reduced-motion`. |
| **Light and dark** | Follows the system theme, with a manual toggle. |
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
Jekyll and publish the file as is.

## Related

- [online-cv](https://github.com/moisesjurad0/online-cv): my résumé, kept alive at
  [moisesjurad0.github.io/online-cv](https://moisesjurad0.github.io/online-cv).
- [design-and-ship](https://github.com/moisesjurad0/design-and-ship): measure first, get a GO, then execute in one batch.
- [panoptic-board](https://github.com/moisesjurad0/panoptic-board): one page for the person who runs many AI agents.

## License

Code: MIT. Texts and images: all rights reserved.
<!-- TODO(owner): confirm the license before publishing and add the LICENSE file. -->

---

## Español

**De la idea a la operación, de punta a punta.** Portafolio personal de Moisés Jurado, desarrollador
y arquitecto senior en Lima, Perú. Es un único archivo HTML, bilingüe (EN | ES), sin dependencias ni
paso de compilación. Para verlo en local: `python -m http.server 8000` y abrir `http://localhost:8000`.
Mi CV en línea sigue vivo en [moisesjurad0.github.io/online-cv](https://moisesjurad0.github.io/online-cv).