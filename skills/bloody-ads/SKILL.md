---
name: bloody-ads
description: Make ads as code with Bloody Ads - stills, 6-15 s motion ads and 10-90 s films in scenes with sound, one Blood file per ad, for 9:16, 4:5, 1:1 and 16:9 as PNG and H.264 MP4, with a checker for safe zones, contrast, feed size, pacing and loudness. Use when asked to create, change, vary, check or render an ad, a commercial or a launch film in this repository.
---

# Bloody Ads

An ad is a function: canvas shape and second in, picture out. The still is one frame of the film.
There are no templates here, and adding one is a mistake: two ads that share a layout are one ad twice.

## Before any code

Write these four down. If the third is weak, the ad is weak, and no layout will save it.

1. Who sees it, and what they are doing when it appears.
2. The one thing they should believe afterwards.
3. The idea: something they **see** that makes them conclude it. "A cup cut in half by the frame: the
   second is half price." Not a mood, not an adjective.
4. What proves it: a real product, a real screen, a real number, a real quote. Never invent testimonials,
   customers, figures or logos. Mark placeholder prices and demo data as such when you hand over.

Then choose the least that carries it: a still; `motion` when one thing changes (6 to 15 s); `film` when there
is a before and an after (10 to 90 s, best at 15 to 30).

## People, hands, photographs and 3D

Hard rule: **never sculpt photoreal human hands, faces, skin, people or animals out of shapes in code.** Not with paths and gradients on
the Blood canvas, not from primitives, vertex maths or sculpt strokes in a 3D script. They come out uncanny and clay-like, and one fake
hand costs the whole ad its trust. More detail does not rescue it, so do not try "just a hand" or "just a silhouette holding it".

The rule is about that and nothing else. Where things belong:

| The idea needs | Use |
|---|---|
| A real person, hand, pet or lifestyle moment | A real photo, by the steps below |
| A product, pack, device, furniture, a studio set, a lit room, a camera move, 3D motion | 3D with Baku: [references/3d.md](references/3d.md) |
| A character or creature that acts | 3D with an imported asset: a real mesh with its rig and materials (glTF, `.blend`, MakeHuman, a CC0 library), its licence checked and kept beside it |
| A mascot, toy or cartoon figure | 3D, modelled or imported, so plainly stylised that nobody takes it for a photograph |

An imported human that is meant to pass for real gets looked at closely, hands and eyes above all; if it looks like clay, it goes.
Never present a rendered or generated person as a customer, nor a render as a photo of something that happened.

When the idea needs a real person, a hand or real life, settle it before any code, in this order:

1. **Ask for a real photo first.** Ask the user to drop their product photo, lifestyle shot or brand image into their folder,
   `brands/<brand>/`. Then compose the ad around it: `b.photo`, `b.cover` and `b.place`, words clear of faces and hands, every
   shape looked at and verified.
2. **Use a real photographic plate**, if the user wants you to source one: a CC0 or licensed stock photo, or a picture from an
   outside photo or image tool they approve. Open the source page and check that the licence allows advertising; a licence for the
   photo does not always cover the people in it, so say what is unclear. Keep the source and licence beside the file. It comes in
   as an image, never as hand-coded shapes; Bloody Ads does the layout, type, callouts, motion, `check` and `verify`. Never pass
   off a stock or generated person as a customer.
3. **Change the idea to what code draws well**, if there is no real photo: editorial type, clean product packs and geometric
   hardware, comparison tables, interface and data callouts, motion graphics, a 3D scene. Say why, and propose one sharp idea of that kind.
   Do not fake the human, and do not leave a drawn stand-in for later.

## The loop

```
./bloody-ads init <ad> [--film]        a blank with its roles
./bloody-ads contact <ad>              every canvas on one sheet: look at it
./bloody-ads strip <ad>                a film at a glance: look at it
./bloody-ads story <ad> --format all   every scene, coming in and standing: look at it
./bloody-ads check <ad>                what a machine can tell, and what the ad exempts itself from
./bloody-ads shot <ad> --feed --ui     as a phone shows it, with a platform's buttons over it
./bloody-ads shot <ad> --format 4x5 --at 2.4 --crop 0,600,540,400      one place, close up
./bloody-ads sound <ad>                the soundtrack as a WAV, with its loudness
./bloody-ads 3d <ad>                   renders its 3D scenes with Baku, if it has any (--at 1.5: one frame to look at)
./bloody-ads voice <ad>                speaks ads/<ad>/voice.txt, if the film wants a voice
./bloody-ads render <ad>               check, then PNGs and MP4s in out/<ad>/
./bloody-ads verify <ad>               check, and the same bytes twice
```

`check` passing means nothing is broken. It does not mean the ad is good: open the pictures every time.
A build takes seconds and most sheets less than one, so look often.

Copy, prices and colours are controls: `./bloody-ads params <ad>`, then `--set headline="..."` works with every
command without compiling. `save <ad> <take> --set ...` keeps a variant in `ads/<ad>/takes/`; `--take <take>` uses it.
`render` checks first and writes nothing for an ad that fails. `--no-check` is for looking into a fault; never hand
over what it made.

Read the `exempt` lines of `check` as closely as its findings. Each is a rule that the ad switched off by its own word:
`.Detail`, `bleed`, `under`, a `claim`, a struck price, a brand on a product. Every one needs a reason you can say aloud.

## Writing one

[references/board.md](references/board.md) lists all there is to draw with; [references/film.md](references/film.md) has scenes, camera,
arriving words and sound; [references/3d.md](references/3d.md) has 3D. Read the second only for something that moves and the third only
for 3D. The ads in `ads/` show them in use; take their
technique, never their layout.

- Lay words out in `b.safe`. Pictures may use all of `b.frame`. At 9:16 the lower 672 px belong to the
  platform: put the product there, never words.
- Ask where a 9:16 ad will run. For one platform list `9x16-meta` (Stories and Reels), `9x16-tiktok` or `9x16-shorts`;
  the words get the room that platform leaves. Plain `9x16` runs anywhere and has the least room.
- Order of code is order of importance: place what leads, read its `box`, give the rest what remains.
- Let each shape have its own composition. `b.pick(core.Per { tall, portrait, square, wide })` gives one decision
  four answers; when one layout does not suit a shape, branch on `b.is(.Tall)`.
- Say what every text is for: `.Headline`, `.Support`, `.Price`, `.Cta`, `.Brand`, `.Legal`. `.Detail` is only for
  lettering inside a picture, such as a recreated screen. Do not call copy a detail to silence the checker.
- A price is a `.Price`, however large. What it used to cost is struck out with `b.strike`, not with a line of your own.
- Draw a button with `b.button` and a pointer with `b.callout`, so that the box and the end of the line are judged too.
  Keep both words and buttons off the product.
- One face with a strong voice, two at most. Tighten large type (`track: -0.03` or so), lead it at 0.9 to 1.1.
- Dim words with `board.blend` towards the ground, not with alpha: contrast is measured on the result.
- A price or a date appears once in the code, as a control.

## Moving

- Everything follows from `b.t`. Nothing remembers the frame before, so nothing can drift.
- The first frame already has something to look at. Feeds start muted and people leave within a second.
- It must work without sound. Then give it sound.
- Move things for a reason in the idea: the second cup stops at half because it costs half. If everything
  moves, nothing does.
- Words arrive once, stand still, and get read. The checker allows 0.3 s and 0.25 s a word; give more.
- A voice is optional. Ask before `./bloody-ads voice --setup`: it downloads about 200 MB. It speaks English; for another language ask
  for a recording (`--wav`) or a program (`--with`). Say in the hand-over that the voice is synthetic.
- 3D is optional too. Ask before `./bloody-ads setup --with-3d`: it downloads 203 MB and takes 810 MB of disk, outside this folder. Reach for it when light, depth or a
  turn is the idea, not to decorate.
- Hook in at most 5 s, then the case, then an end card that stands at least 1.5 s with brand and call to action.

## Done

Contact sheet, feed shot, and for each shape the strip or story looked at, all of them; `verify` ends in `ok`. Then say
what is invented, what is unproved, whether you listened to the sound or only measured it, and what the person
still has to decide.
