# Bloody Ads

**Ads as code.** One [Blood](https://github.com/anomalyco/blood) file draws a still, a short motion ad, or a whole film
in scenes with its own soundtrack, for every canvas from 9:16 to 16:9. Everything is drawn on the CPU, a checker says
what a phone or a platform would spoil, and the same source gives the same bytes every time.

There are no templates and no editor. You, or your coding agent, write the ad; the engine gives you type, light,
scenes, a camera, sound and a hard-to-please proofreader.

![Sundown, a film in four scenes](docs/proof/sundown-16x9-story.jpg)

## Quick start

You need macOS on Apple silicon (see [limits](#limits)), `curl`, and `ffmpeg` with libx264 for films
(`brew install ffmpeg`).

```sh
./bloody-ads setup                    # Blood 0.0.23 into .toolchain/, no global install
./bloody-ads list
./bloody-ads contact night_train      # every canvas on one sheet, in out/night_train/
./bloody-ads story small_hours        # a film, scene by scene
./bloody-ads render sundown           # PNGs and H.264 MP4s
```

Blood keeps the packages it fetches and what it has compiled in `~/.cache/blood`, as every Blood project does. A Blood
you have installed yourself is neither used nor changed.

Your own:

```sh
./bloody-ads init my_ad               # a blank still with its roles
./bloody-ads init my_film --film      # a blank film in three scenes
```

With an agent: open this repository in it and ask for an ad. [AGENTS.md](AGENTS.md) and the skill in
[skills/bloody-ads](skills/bloody-ads/SKILL.md) tell it how to work: idea first, look at every sheet, then the checks.

## What is in it

Every brand, product, price and incident below is invented. The Pascal quotation is real.

| Ad | What it is | See |
|---|---|---|
| [`night_train`](ads/night_train/ad.blood) | A still for a sleeper train, in four shapes | [sheet](docs/proof/night_train-contact.jpg) · [in the feed](docs/proof/night_train-feed-ui.jpg) |
| [`second_half`](ads/second_half/ad.blood) | 7.5 s for a cup: the second one is half price | [sheet](docs/proof/second_half-contact.jpg) · [strip](docs/proof/second_half-9x16-strip.jpg) · [film](docs/proof/second_half-9x16.mp4) |
| [`less_time`](ads/less_time/ad.blood) | 10.5 s of type for a writing tool | [sheet](docs/proof/less_time-contact.jpg) · [strip](docs/proof/less_time-9x16-strip.jpg) · [film](docs/proof/less_time-9x16.mp4) |
| [`small_hours`](ads/small_hours/ad.blood) | A 23 s launch film for a deploy tool, five scenes | [story](docs/proof/small_hours-16x9-story.jpg) · [16:9](docs/proof/small_hours-16x9.mp4) · [9:16](docs/proof/small_hours-9x16.mp4) |
| [`sundown`](ads/sundown/ad.blood) | A 21 s spot for a lamp, four scenes | [story](docs/proof/sundown-9x16-story.jpg) · [16:9](docs/proof/sundown-16x9.mp4) · [9:16](docs/proof/sundown-9x16.mp4) |

![Night train, four shapes](docs/proof/night_train-contact.jpg)
![Small hours, five scenes](docs/proof/small_hours-16x9-story.jpg)

## What an ad looks like

An ad is a function from a canvas and a second to a picture. A film adds a reel of scenes and a score.

```blood
let r = core.Reel.new()
r.cut("alarm", .Hook, core.beat(BPM, 6.0))
r.join("graph", .Body, core.beat(BPM, 8.0), .Zoom, 0.6)
r.join("call", .Cta, core.beat(BPM, 8.0), .Cover { x: -1.0, y: 0.0 }, 0.7)

fn score(_: Ad, _c: core.Controls, mut m: sound.Mix) {
    m.bed(groove.play(), 0.0, -4.0)
    m.hit(sound.impact(), r.at("graph") + 1.9, -6.0, 0.0)
    if m.file("voice") is .Some(v) { m.speak(v, 0.6, 0.0) }     // the music gives way to it
}
```

- **Type**: variable fonts, lines broken evenly, sized to fit and aligned by their ink; words or letters that arrive,
  leave and change colour one by one.
- **Light and shape**: paths, plots, gradients, soft pools of light, grain, masks, tilt in perspective.
- **Film**: ten joins between scenes, a camera with depth, keys, motion blur, captions that follow a voice.
- **Sound**: a small synthesizer for music beds and effects, your own files, ducking under a voice, mastering to
  -16 LUFS. An ad without a score gets a silent track, so players and platforms never miss one.
- **Controls**: copy, prices and colours change with `--set headline="..."` and no compiling; keep a set as a take.

## Proving it

```sh
./bloody-ads check        # types, then every canvas, film and soundtrack against the rules
./bloody-ads test         # every package, the vendored ones included
./bloody-ads lint
./bloody-ads verify       # everything drawn and encoded twice: the same bytes, or it fails
./bloody-ads probe        # what ffprobe says about the MP4s
```

`./bloody-ads rules` lists what the checker asks for: safe zones, contrast, size in a 390 px feed, reading time, flashes,
hook and end card, loudness and more. It proves that nothing is broken. It cannot tell whether the idea is any good,
so look at the sheets.

## How it is built

| Where | What |
|---|---|
| `src/core` | rectangles, canvases and safe zones, controls, time, reels |
| `src/sound` | clips, synthesizer, step patterns, the mix |
| `src/board` | the canvas: type, pictures, shapes, groups, scenes, camera, marks |
| `src/check` | the rules, with an ad that breaks each |
| `src/host` | commands, review sheets, encoding, verifying |
| `ads/` | the ads, one small program each |
| `brands/faces` | open fonts, their licences beside them |
| `vendor/` | the CPU renderer, from Napkin Canvas |

In `src/`, each layer knows only the ones above it in this table. `pkg` and `examples/` exist because the vendored tests read their files from
those paths.

## Limits

- Tested on macOS on Apple silicon. Linux archives of the compiler are pinned in `scripts/BLOOD_SHA`, but untried.
- Byte for byte means on one machine with one ffmpeg. Another build of x264 may encode the same frames differently.
- The 9:16 safe zone is the strictest edge of what others report for Reels, TikTok and Shorts. None of it was
  measured by us, and platforms change; sources are in [`src/core/format.blood`](src/core/format.blood).
- It draws in two dimensions. For path-traced film, use Bloodshot and bring its frames in as pictures.
- There is no text-to-speech. Record or generate a voice elsewhere and name the file.
- Blood is young and so is this. Expect things to change.

## Thanks and licence

[MIT](LICENSE). The renderer in `vendor/` comes unmodified from Napkin Canvas (908a09f, MIT; see
[THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md)). The fonts are under the SIL Open Font License. Scenes, sound and
the way of working with agents owe much to [Bloodshot](https://github.com/anomalyco/bloodshot); no code of it is here. Bloody Ads
is independent of both projects and of every platform it names.
