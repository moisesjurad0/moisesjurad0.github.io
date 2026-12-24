# ADR 0004: One wheel gesture moves one slide, with our own interruptible animation

- Status: Accepted
- Date: 2026-12-18 (`947fc63`), changed 2026-12-19 (`bdaf9f1`)

## Context

The deck scrolls horizontally with `scroll-snap`, and the wheel is vertical. `947fc63` made "one gesture move one slide; the rest of the run (fast spin, momentum) is swallowed instead of queued, and the opposite direction responds at once (no lock)". The next day `bdaf9f1` changed it so that "every notch moves one slide (capped at the ends)" and "nothing is queued after a burst, so the old hang cannot come back".

## Decision

A `wheel` listener on `<main>` (non-passive, so it can call `preventDefault`) converts vertical movement into slide steps:

- a mouse notch (a delta of 80 px or more, or a line-mode tick) moves `round(|delta| / 100)` slides, at least one;
- smaller deltas, as a trackpad sends them, accumulate and move one slide per 100 px;
- the accumulator restarts after 200 ms without events or a change of direction;
- Ctrl+wheel (zoom) and mostly horizontal movement are left to the browser.

The slide change itself is a `requestAnimationFrame` tween written in the page (`glide`), not the browser's smooth scroll: it lasts between 140 and 380 ms, turns scroll snapping off while it runs, and a new target starts from the current position, so a new input can interrupt it. Every way of moving (wheel, arrow keys, `PageUp`/`PageDown`, `Home`/`End`, dots, buttons, menu links, hash change) goes through `goTo`. With `prefers-reduced-motion: reduce` the page jumps with no animation.

## Consequences

- A fast spin travels several slides quickly and a reversal answers at once; the history of `947fc63` and `bdaf9f1` records that earlier versions hung or queued movement.
- The page takes over the wheel inside the deck, so the browser's own wheel behavior there is replaced.
- The thresholds (80, 100 and 200) are fixed numbers in the script; the repository records no measurement behind them.

## Alternatives considered

Not recorded.
