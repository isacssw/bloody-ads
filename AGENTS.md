# Working in this repository

Two kinds of work happen here.

**Making or changing an ad.** Read [skills/bloody-ads/SKILL.md](skills/bloody-ads/SKILL.md) first and follow its loop. Touch only `ads/<ad>/`
(and `brands/` for a new face with its licence).

**Never sculpt a real-looking person in code.** This is a hard rule for every ad. Do not build photoreal human hands, faces, skin,
people or animals out of shapes: not with Blood canvas calls, not from primitives, vertex maths or sculpt strokes in a 3D script.
They come out uncanny and clay-like, and people stop trusting the ad. Nor pass a render off as a photograph of real life. When a
brief calls for a real person, a hand or a lifestyle shot, go in this order:

1. **Ask for a real photo first**: a product photo, lifestyle shot or brand image in the user's folder under `brands/`. Build and
   verify the ad around it.
2. **Use a real photographic plate**, if the user wants you to find one: a CC0 or licensed stock photo whose licence you have
   checked, or an outside photo or image tool they approve. It comes in as an image file, never as hand-coded shapes.
3. **Change the idea to what code draws well**, if there is no photo: editorial type, clean packs and geometric hardware, comparison
   tables, interface and data callouts, motion graphics, or a 3D scene. Propose it; do not fake the human.

**3D is welcome, and the rule does not stand in its way.** With `./bloody-ads 3d` (optional, Baku) you may render products, packs,
hardware, sets, lit rooms, studio scenes, camera moves and 3D animation. Characters and creatures are fine too when they are real
assets (a mesh with its rig and materials from a `.glb` or `.blend` whose licence allows it) or are plainly stylised and meant
to be. What is banned is only the hand-coded stand-in for a real one.

The skill has [the details](skills/bloody-ads/SKILL.md#people-hands-photographs-and-3d).

**Changing the engine.** Then the rest of this page.

- Commands: `./bloody-ads help`. Never call a global `blood`; the pinned one is `.toolchain/blood-*/bin/blood`, put there by
  `./bloody-ads setup`. Never install or update Blood outside `.toolchain/` (its cache in `~/.cache/blood` is
  its own business).
- Layers: `core < sound < board < check < host < ads`. A package uses only those to its left; no ad uses another ad.
- `vendor/` stays byte for byte as it came. Work around it in `src/board`.
- Everything is a function of the canvas, the second and the controls. No clocks, no global random numbers (use `core.dice`, `core.wander`),
  no state between frames, nothing from the network. 3D comes in as finished frames: only `3d` starts Baku, and `setup`, `test`, `lint`,
  `check`, `render` and `verify` have to work without it.
- What fails must say what was asked, what was there and what to do. No silent fallback, except the documented one: an
  optional sound that is missing.
- A new rule goes in `src/check/rules.blood` with its line in `rules()` and a test ad that breaks it.
- Do not add templates, layout presets or an editor. If two ads want the same thing, it is a primitive, not a layout.
- `///` on what is public, `//` only for a reason the code cannot show.

Before you hand over: `./bloody-ads test`, `lint`, `check`, `verify`, and look at the sheets of every ad your change can reach. Say what you
did not run. If pictures changed on purpose, run `render`, `proof` and `scripts/docs`.
