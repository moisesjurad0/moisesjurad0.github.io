# ADR 0003: Slides are built at runtime so that none of them scrolls

- Status: Accepted
- Date: 2026-12-18 (`947fc63`)

## Context

The page is a horizontal deck of four sections: home, projects, skills and contact. The commit message of `947fc63` states the goal: "sections made of blocks (projects, skills) are paginated at runtime into as many slides as the viewport needs, so no slide scrolls on desktop or mobile".

## Decision

In the HTML, a section is either one slide, or it contains `.group` elements whose `.flow` children are the blocks (the project stages, the skill cards). On load and on every resize (debounced by 120 ms) and language change, `layout()` empties `<main>` and builds the slides again from that authored structure: it adds one block at a time to a slide and, when the slide's `scrollHeight` exceeds its `clientHeight`, takes that block back out and starts a new slide. A section that was split gets a `1/2`-style label on its heading and a repeated heading; the original heading nodes are the ones on the first slide. If a single block is taller than the screen, `fit()` shrinks the slide with `zoom`, in steps of 0.05 down to 0.5.

Navigation state (dots, `n / total` counter, top menu highlight, URL hash) is set in one function, `update`, so every input ends in the same place.

The script adds a `js` class to `<html>` as the page loads; only then are slides set to `overflow:hidden`. Without JavaScript the sections are plain slides that can scroll.

## Consequences

- The number of slides depends on the screen. Measured in headless Chrome on 2026-12-23 at `bdaf9f1`: 8 slides at 1280x720, 11 at 390x844, 18 at 844x390, the same in English and Spanish.
- A deep link such as `#caso-ship` points at a block, not at a slide: the hash is looked up in an `anchors` map that `layout()` refills each time.
- The layout work is repeated on every resize and language change, and it measures real rendering, so it cannot be checked by reading the HTML alone.
- `zoom` is a last resort and makes text smaller on very short screens (a phone in landscape, per the comment in `fit()`).

## Alternatives considered

Not recorded.
