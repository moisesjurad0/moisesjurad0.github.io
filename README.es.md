<div align="center">

<img src="docs/logo.svg" width="96" alt="Marca de moisesjurad0.github.io">

# moisesjurad0.github.io

**Portafolio de Moises Jurado: Python Engineer | Backend | DevOps.**
Proyectos públicos, habilidades y contacto, en un solo archivo HTML.

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Static HTML](https://img.shields.io/badge/stack-static%20HTML-brightgreen.svg)](index.html)
[![Zero dependencies](https://img.shields.io/badge/dependencies-0-brightgreen.svg)](index.html)
[![Live site](https://img.shields.io/badge/live-moisesjurad0.github.io-0b57a4.svg)](https://moisesjurad0.github.io)
[![Links](https://github.com/moisesjurad0/moisesjurad0.github.io/actions/workflows/links.yml/badge.svg)](https://github.com/moisesjurad0/moisesjurad0.github.io/actions/workflows/links.yml)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

[English](README.md) | Español

<a href="docs/screenshot-home.png"><img src="docs/screenshot-home.png" alt="Diapositiva de inicio del portafolio: el titular «I take a system from idea to operation, end to end», una breve introducción y la barra de navegación" width="100%"></a>

</div>

---

## Por qué

Un portafolio se lee en un minuto, en la pantalla que tenga quien lo abre. Este está pensado para eso: cuatro secciones como un mazo de diapositivas, cada una del tamaño de una pantalla (si una sección no cabe, se divide en más diapositivas) y ninguna petición a terceros, así que se abre igual desde un servidor o desde el disco.

> La página es un solo archivo que se lee de una sentada. Las razones de cada decisión están en [docs/adr](docs/adr/).

## Qué es

Un mazo horizontal con cuatro secciones: inicio, proyectos, habilidades y contacto. Es un **único archivo HTML**
(más una foto) que puedes leer, bifurcar y alojar donde quieras.

| | |
|---|---|
| **Un archivo** | `index.html` con CSS y JS integrados. Sin paso de compilación, sin framework, sin CDN. |
| **Dos idiomas** | Inglés por defecto, español con el selector `EN \| ES`. Todo el texto vive en un diccionario. |
| **Nada se desplaza** | Cada diapositiva cabe en una pantalla, en escritorio y en móvil. Lo que no cabe se divide en más diapositivas. |
| **Navegación** | Rueda del ratón (un gesto, una diapositiva), flechas, puntos o deslizar. Respeta `prefers-reduced-motion`. |
| **Claro y oscuro** | Sigue el tema del sistema (`prefers-color-scheme`). No hay interruptor manual. |
| **Accesible** | Enlace para saltar, regiones, estados de foco y uso solo con teclado. |

## Cómo funciona

```mermaid
flowchart LR
    A[Carga index.html] --> B[lee ?lang= o la elección guardada, por defecto en]
    B --> C[applyLang: rellena cada nodo data-i18n]
    C --> D[layout: reconstruye las diapositivas desde las secciones]
    D --> E[goTo: puntos, contador, navegación, hash]
    F[rueda / teclas / deslizar / puntos / enlaces] --> E
    G[cambio de tamaño] --> D
    C -. cambio de idioma .-> D
```

Las diapositivas se reconstruyen en el navegador cada vez que cambia el tamaño de la ventana o el idioma, porque el texto traducido cambia cuánto cabe. Los detalles están en [docs/design/overview.md](docs/design/overview.md).

## Inicio rápido

```bash
git clone https://github.com/moisesjurad0/moisesjurad0.github.io.git
cd moisesjurad0.github.io
python -m http.server 8000   # luego abre http://localhost:8000
```

O haz doble clic en `index.html`.

### Publicación

GitHub Pages sirve la raíz del repositorio desde `main`. El archivo vacío `.nojekyll` le indica a Pages que omita
Jekyll y publique los archivos tal cual.

## Preguntas frecuentes

**¿Qué no hace?** No tiene analítica, formularios, interruptor manual de tema ni detección del idioma del navegador: se abre en inglés hasta que eliges otro. Este repositorio no tiene pruebas automáticas ni CI; [docs/design/overview.md](docs/design/overview.md#test-strategy) enumera lo que se revisó y lo que no.

**¿Llama o recoge algo?** No. La página no carga scripts, fuentes ni imágenes de otro sitio y no tiene analítica ni formularios; sus enlaces a LinkedIn, GitHub y el CV solo se abren cuando haces clic.

**¿Cuándo es la forma equivocada?** Para contenido que cambia a menudo o crece más allá de unas pocas secciones: texto, marcado y script comparten un archivo, así que cada edición toca el mismo lugar ([ADR 0001](docs/adr/0001-one-html-file-no-build.md)).

## Documentación

- [docs/design/overview.md](docs/design/overview.md): objetivos, requisitos, arquitectura, modos de fallo y qué se comprobó (en inglés)
- [docs/adr/](docs/adr/): por qué está construido así (0001 a 0006, en inglés)
- [docs/README.md](docs/README.md): índice de lo anterior
- [CONTRIBUTING](CONTRIBUTING.md) · [SECURITY](SECURITY.md) · [CHANGELOG](CHANGELOG.md)

## Cómo contribuir

Se agradecen los reportes de errores y las correcciones de traducción. Lee [CONTRIBUTING.md](CONTRIBUTING.md). El CI falla ante cualquier enlace, ancla o imagen interna rota (`tools/check_links.py`).

## Sobre el autor

**Moises Jurado** es Python Engineer, con foco en backend y DevOps. Esta página reúne sus proyectos públicos, sus habilidades y su contacto.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-moisesjurad0-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/moisesjurad0/)
[![Credly](https://img.shields.io/badge/Credly-certifications-FF6B00?logo=credly&logoColor=white)](https://www.credly.com/users/moisesjurad0)
[![GitHub](https://img.shields.io/badge/GitHub-moisesjurad0-181717?logo=github&logoColor=white)](https://github.com/moisesjurad0)

**Del mismo autor:** [design-and-ship](https://github.com/moisesjurad0/design-and-ship) · [panoptic-board](https://github.com/moisesjurad0/panoptic-board) · [cv](https://github.com/moisesjurad0/cv) (en línea en [moisesjurad0.github.io/cv](https://moisesjurad0.github.io/cv/))

## Licencia

[MIT](LICENSE) © Moises Jurado
