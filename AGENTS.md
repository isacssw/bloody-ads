# Working in this repository

Two kinds of work happen here.

**Making or changing an ad.** Read [skills/bloody-ads/SKILL.md](skills/bloody-ads/SKILL.md) first and follow its loop. Touch only `ads/<ad>/`
(and `brands/` for a new face with its licence).

**Changing the engine.** Then the rest of this page.

- Commands: `./bloody-ads help`. Never call a global `blood`; the pinned one is `.toolchain/blood-*/bin/blood`, put there by
  `./bloody-ads setup`. Never install or update Blood outside `.toolchain/` (its cache in `~/.cache/blood` is
  its own business).
- Layers: `core < sound < board < check < host < ads`. A package uses only those to its left; no ad uses another ad.
- `vendor/` stays byte for byte as it came. Work around it in `src/board`.
- Everything is a function of the canvas, the second and the controls. No clocks, no global random numbers (use `core.dice`, `core.wander`),
  no state between frames, nothing from the network.
- What fails must say what was asked, what was there and what to do. No silent fallback, except the documented one: an
  optional sound that is missing.
- A new rule goes in `src/check/rules.blood` with its line in `rules()` and a test ad that breaks it.
- Do not add templates, layout presets or an editor. If two ads want the same thing, it is a primitive, not a layout.
- `///` on what is public, `//` only for a reason the code cannot show.

Before you hand over: `./bloody-ads test`, `lint`, `check`, `verify`, and look at the sheets of every ad your change can reach. Say what you
did not run. If pictures changed on purpose, run `render`, `proof` and `scripts/docs`.
