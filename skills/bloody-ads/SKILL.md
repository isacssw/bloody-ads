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

## People, hands and photographs

Hard rule: **never draw or procedurally model photoreal people, human hands, faces, skin, animals or real-world lifestyle
photography in code.** Not with paths and gradients on the Blood canvas, not with a procedural 3D or Blender script whose
frames you bring in. They come out uncanny and clay-like, and one fake hand costs the whole ad its trust. More detail does not
rescue it, so do not try "just a hand" or "just a silhouette holding it".

When the idea needs a person, a hand or a real place, settle it before any code, in this order:

1. **Ask for a real photo first.** Ask the user to drop their product photo, lifestyle shot or brand image into their folder,
   `brands/<brand>/`. Then compose the ad around it: `b.photo`, `b.cover` and `b.place`, words clear of faces and hands, every
   shape looked at and verified.
2. **Use a real photographic plate**, if the user wants you to source one: a CC0 or licensed stock photo, or a picture from an
   outside photo or image tool they approve. Open the source page and check that the licence allows advertising; a licence for the
   photo does not always cover the people in it, so say what is unclear. Keep the source and licence beside the file. It comes in
   as an image, never as hand-coded shapes; Bloody Ads does the layout, type, callouts, motion, `check` and `verify`. Never pass
   off a stock or generated person as a customer.
3. **Change the idea to what code draws well**, if there is no real photo: editorial type, clean product packs and geometric
   hardware, comparison tables, interface and data callouts, motion graphics. Say why, and propose one sharp idea of that kind.
   Do not fake the human, and do not leave a drawn stand-in for later.

## The loop

```
./bloody-ads init <ad> [--film]        a blank with its roles
./bloody-ads contact <ad>              every canvas on one sheet: look at it
./bloody-ads strip <ad>                a film at a glance: look at it
./bloody-ads story <ad> --format all   every scene, coming in and standing: look at it
./bloody-ads check <ad>                what a machine can tell
./bloody-ads shot <ad> --feed --ui     as a phone shows it, with a platform's buttons over it
./bloody-ads shot <ad> --format 4x5 --at 2.4 --crop 0,600,540,400      one place, close up
./bloody-ads sound <ad>                the soundtrack as a WAV, with its loudness
./bloody-ads voice <ad>                speaks ads/<ad>/voice.txt, if the film wants a voice
./bloody-ads render <ad>               PNGs and MP4s in out/<ad>/
./bloody-ads verify <ad>               check, and the same bytes twice
```

`check` passing means nothing is broken. It does not mean the ad is good: open the pictures every time.
A build takes seconds and most sheets less than one, so look often.

Copy, prices and colours are controls: `./bloody-ads params <ad>`, then `--set headline="..."` works with every
command without compiling. `save <ad> <take> --set ...` keeps a variant in `ads/<ad>/takes/`; `--take <take>` uses it.
`render` does not judge: run `check` before you hand anything over.

## Writing one

[references/board.md](references/board.md) lists all there is to draw with; [references/film.md](references/film.md) has scenes, camera,
arriving words and sound. Read the second only for something that moves. The ads in `ads/` show them in use; take their
technique, never their layout.

- Lay words out in `b.safe`. Pictures may use all of `b.frame`. At 9:16 the lower 672 px belong to the
  platform: put the product there, never words.
- Order of code is order of importance: place what leads, read its `box`, give the rest what remains.
- Let each shape have its own composition. `b.pick(core.Per { tall, portrait, square, wide })` gives one decision
  four answers; when one layout does not suit a shape, branch on `b.is(.Tall)`.
- Say what every text is for: `.Headline`, `.Support`, `.Cta`, `.Brand`, `.Legal`. `.Detail` is only for
  lettering inside a picture, such as a recreated screen. Do not call copy a detail to silence the checker.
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
- Hook in at most 5 s, then the case, then an end card that stands at least 1.5 s with brand and call to action.

## Done

Contact sheet, feed shot, and for each shape the strip or story looked at, all of them; `verify` ends in `ok`. Then say
what is invented, what is unproved, whether you listened to the sound or only measured it, and what the person
still has to decide.
