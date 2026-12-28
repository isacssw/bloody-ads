# What there is to draw with

Values are in the canvas's own pixels. `b.u` is a hundredth of the short side. Paths are looked for in
`ads/<ad>/assets/`, then `brands/`.

## The ad

```blood
board.Ad { name, idea, faces: [board.FaceFile { name, file }], pictures: [board.PictureFile { name, file }],
           motion: .Some(board.Motion { seconds: 8.0, poster: 4.2 }), formats: ["9x16", "4x5", "1x1"] }
```
Also there: `16x9`, `1.91x1`, and for one platform only `9x16-meta` (Stories and Reels), `9x16-tiktok`, `9x16-shorts`.
`9x16` keeps clear of all three at once. Every one of them is `.Tall`. `poster` is the second that becomes the still.
`impl board.Art for Ad` has `controls(_, mut c)` and `draw(_, mut b)`, and `score(_, c, mut m)` if it is to be heard.
Leave `motion` out for a still; use `film` instead for scenes (see [film.md](film.md)).

Controls: `c.text(name, value, most_words, help)`, `c.number(name, value, min, max, help)`,
`c.color(name, "#rrggbb", help)`, `c.choice(name, value, [..], help)`. Read them with `b.say`, `b.num`, `b.tint`.

## Room

`b.frame`, `b.safe`: `core.Rect { l, t, r, b }` with `w() h() cx() cy() moved inset cut_left cut_right cut_top
cut_bottom anchor join meet`. `core.rect(x, y, w, h)` makes one.
The `cut_*` give two back, the piece cut off and the rest: `let (bar, rest) = b.safe.cut_top(120.0)`. `core.Rect { t: head.box.b + 40.0, ..b.safe }`
is what is left under a headline.

## Words

`board.Type { face, wght, wdth, opsz, track, lead, align, tabular, split }`; `opsz` follows the size by itself.

- `b.fit(type, text, room, most_lines, most_size)`: the largest setting, with even lines. `\n` forces a break.
- `b.set(type, text, size, room)`: at a size of its own, broken where the room is too narrow.

Both give a `Block`: `box` runs from cap height to last baseline and from ink to ink, so it aligns by eye.
`moved(dx, dy)`, `centered(rect)`, `on(baseline)`, `placed(scale, dx, dy)`, `line(i)`, `baseline(i)`, `word(i)`,
`only([i, ..])`, `toward(other, k)`: the same words travel, each on its own, to another setting.

- `b.ink(role, block, color)`; `b.ink_by(role, block, { i => color })` colours word by word.
- `b.strike(role, block, from_word, color, line_color)` inks it struck out from that word on: `was $12` from word 1.
- `b.button(rect, radius, label_block, color, ink)`: the box, and the label in its middle, as the `.Cta`. A `.Cta` inked on
  a box from `fill`, `edge` or `wash` counts as a button too; one drawn with `path` or `disc` is not seen.
- `b.callout([(x, y), ..], width, color, "what it means")`: a line whose last point has to lie on a `.Product`, or on a
  part claimed as `.Detail`. A `line` or `plot` is only a line, and nobody checks where it ends.
- `b.mark(role, "what it says") { mut b => .. }` makes several inks one mark, for a line whose words move apart.

## Pictures

`b.photo("name")` has `w`, `h`. `b.place(photo, rect, board.As { role: .Product, text, bleed, clear, under })` draws it
whole and answers for it; `bleed: true` says it is meant to run off, `under: true` that words may lie on it (a seal, a
printed pack; never a button). Its see-through parts do not count as product. `b.cover(photo, rect, x, y)` fills a rect
around a focus. `b.lay_photo(photo, rect)` draws without a mark. `b.claim(rect, board.As ..)` says that what you
drew there, such as a logo from paths, is a mark; `clear` is the room it wants. Claim after drawing, outside of faded or
blurred groups, and only the place it takes up: each half has to hold more than ground, light and shadow. A photograph
that fills the canvas is a ground: `lay_photo` it, then claim where the product is in it.
`b.footage("name", second)` is the frame of a 3D plate at its own second, a photo like the others: see [3d.md](3d.md).

## Shapes and light

All numbers are `f32` except `soft` in `plot` and `under`, a `bool` (rounded or straight); `points` is `[(f32, f32)]`; `soft` in
`shadow` and `pool` is a blur in pixels.

`fill(rect, radius, c)` `edge(rect, radius, width, c)` `line(x0, y0, x1, y1, width, c)` `disc(x, y, r, c)`
`path(svg_d, w, h, rect, stroke_or_0, c)` `trace(svg_d, w, h, rect, stroke, c, from, to)` draws a part of it, 0 to 1.
`plot(points, soft, width, c, to)` a curve as far as `to`, `under(points, soft, floor, top, bottom)` the area below it. `wash(rect, radius, from, to, x0, y0, x1, y1)`
`ground(rect, lit, deep, x, y, reach)` `shadow(rect, radius, soft, c)` `pool(oval_rect, soft, c, .Multiply)`
`grain(amount)`. A thing stands when it has two pools under it: a wide soft one and a small dark one.

`board.hex(0x14234a)`, `.fade(a)`, `board.blend(a, b, k)` (OKLab), `board.contrast(a, b)`.

## Groups

`b.group(board.Pose { x, y, scale, turn, cx, cy, yaw, pitch, lens, alpha, blur, smear_x, smear_y, mix }) { mut b => .. }`;
scale, turn and tilt (`yaw`, `pitch`, in perspective from `lens` px) are around `cx, cy`. `b.within(rect, radius) { mut b => .. }`
clips, `b.masked(svg_d, w, h, rect) { mut b => .. }` clips to a path. A closure cannot use `b` from outside in its arguments:
read `b.t` and controls into a `let` first.

## Time

`core.span(from, to)`: `at(t)`, `eased(t, .Out | .InOut | .In | .Expo | .Back | .Linear)`, `after(i, each)`,
`holds(t)`. `core.spring(t, hz, damping)`, `core.mix`, `core.mix_rect`, `core.clamp01`, `core.acts(seconds, hook,
out)`, `core.beat(bpm, n)`.
`core.along([core.key(second, value, ease), ..], t)` follows keys, `core.swell(t, from, to, rise, fall)` comes and goes,
`core.wander(t, hz, seed)` is a steady hand (-1..1), `core.dice(seed)` a fixed random number (0..1).

## Blood, briefly

`let` can be reassigned. `f(mut x)` for free functions, `x.f()` for methods. No imports: `board.hex`, `core.rect`.
`x.to_f32()`, never `as`. `"$name ${a.b}"`. `.clone()` a struct with text in it. One statement a line, `//` comments.
Compiler references: `.toolchain/blood-*/bin/share/skill/references/`.
A package folder without a `.blood` file breaks the build of all ads. `for x in [a, b]` moves `a`: clone it if it is needed after.
