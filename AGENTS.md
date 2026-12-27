# Working in this repository

Two kinds of work happen here.

**Making or changing an ad.** Read [skills/bloody-ads/SKILL.md](skills/bloody-ads/SKILL.md) first and follow its loop. Touch only `ads/<ad>/`
(and `brands/` for a new face with its licence).

**Never fake a person or a photograph in code.** This is a hard rule for every ad. Do not draw or procedurally model photoreal
people, human hands, faces, skin, animals or real-world lifestyle photography: not with Blood canvas calls, not with
a Blender or other 3D script. They come out uncanny and clay-like, and people stop trusting the ad. When a brief calls for one,
go in this order:

1. **Ask for a real photo first**: a product photo, lifestyle shot or brand image in the user's folder under `brands/`. Build and
   verify the ad around it.
2. **Use a real photographic plate**, if the user wants you to find one: a CC0 or licensed stock photo whose licence you have
   checked, or an outside photo or image tool they approve. It comes in as an image file, never as hand-coded shapes.
3. **Change the idea to what code draws well**, if there is no photo: editorial type, clean packs and geometric hardware, comparison
   tables, interface and data callouts, motion graphics. Propose it; do not fake the human.

The skill has [the details](skills/bloody-ads/SKILL.md#people-hands-and-photographs).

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
