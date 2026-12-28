<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/brand/logo-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="docs/brand/logo-light.svg">
    <img src="docs/brand/logo-light.svg" alt="Bloody Ads" width="440">
  </picture>
</p>

<h1 align="center">Make the ad you mean.</h1>

<p align="center"><b>Your ad as code.</b><br>Read every part. See every change. Make the same ad again.</p>

<p align="center">
  <a href="#quick-start">Quick start</a> ·
  <a href="#ads-to-look-at-and-learn-from">Ads</a> ·
  <a href="#under-the-hood">Under the hood</a> ·
  <a href="#limits">Limits</a> ·
  <a href="LICENSE">MIT</a>
</p>

<p align="center">
  <a href="README.md">English</a> |
  <a href="README.zh.md">简体中文</a>
</p>

You know the moment you're looking for. The words. The pause. The product in the light.

**Tell your AI, the way you'd tell a person.** AI is already good at writing code, so Bloody Ads turns the ad into code: every
word, beat, frame and sound is something your AI can place, check and change. It makes a version, looks at it, fixes what is
off, and you keep directing until it's the ad you meant.

**Why code?** An AI image tool hands you a finished picture. Ask for a small fix and it guesses at the pixels again, and
something you liked can change too. Here the picture is drawn from code. Your AI can open it and see why the price sits where it
does, show you exactly what changed between two versions, and draw the same ad again. A new price is a small edit, and
whatever that edit doesn't touch stays put.

[![A lamp ad playing: at 11 p.m. a lamp still glares like noon, then a second lamp dims with the sunset in the window](docs/proof/sundown-loop.webp)](docs/proof/sundown-16x9.mp4)

<p align="center"><b><a href="docs/proof/sundown-16x9.mp4">Watch the whole ad, with sound</a></b> · 21 seconds, made entirely with Bloody Ads</p>

**Still ads, motion ads and full video ads in scenes, with sound.** Shaped for Stories and Reels (`9:16`), the feed (`4:5` and
`1:1`) and widescreen (`16:9`). Free and open source.

## You talk. It makes, checks and changes.

<table>
<tr><th width="50%">What you say</th><th width="50%">What you get</th></tr>
<tr>
<td><b>Start with what you mean</b><br><br><i>“We sell cups. Buy one and the second is half price. Don't just say it. Make people see it.”</i><br><br>Your AI finds the idea, half price so half a cup, and builds it: words, prices, movement and sound.</td>
<td><img src="docs/proof/second_half-draft.jpg" alt="A yellow square ad: The second one's half price. One whole cup, and a second cut in half by the edge of the picture"></td>
</tr>
<tr>
<td><b>Say what bothers you</b><br><br><i>“In the square one, the £32 is sitting in the cup's shadow. Give it some room.”</i><br><br>It moves the prices, runs the checks again and shows you. Before is above, after is below.</td>
<td><img src="docs/proof/second_half-note.jpg" alt="Close up, before and after: the price touches the shadow, then stands clear of it"></td>
</tr>
<tr>
<td><b>Ask for another one</b><br><br><i>“Now a summer version. Orange, and £28.”</i><br><br>Same ad, new colour, new prices, in every shape. Once an ad is right, versions like this are easy to automate.</td>
<td><img src="docs/proof/second_half-summer.jpg" alt="The same ad in orange, with the prices £28 and £14"></td>
</tr>
</table>

Between your messages, your AI goes round the same loop:

1. **Create.** It writes the ad and draws it in every shape you need.
2. **Verify.** It looks at the pictures and runs the checks. Will an app's buttons cover the words? Can you read them on a phone?
   Do they stay up long enough? Is the sound at a sensible level?
3. **Iterate.** It fixes what it finds, then shows you. You say what's still not right.

The checks catch what's broken. Whether the idea is any good is still your call.

<sub>The shop and the messages are invented for this page. The ad, the fix and the summer version are real, and you can
[open them here](ads/second_half).</sub>

## What it draws, and when to bring a photo

**Bloody Ads is great at what code can draw.** Crisp type, product packs, comparisons and offers, social ads in every shape,
video and motion. Your colours and typefaces stay exactly as you set them from one version to the next.

**It can work in 3D too, if you want it.** With an optional extra, your AI can build a product, a studio set or a lit room in 3D, make it
turn or move the camera, and put your words over it. It can use 3D models you bring, animated characters included. See
[Adding 3D](#adding-3d).

**Real people need a real photo.** Hands, faces and scenes from everyday life look fake when they're put together in code, so your AI is
told not to try. Bring a real photo and Bloody Ads builds the ad around it: it places the picture, sets the words, adds the movement
and checks the result.

No photo? Your AI can look for one you're allowed to use, or suggest an idea that works without one.

## Quick start

You need a Mac with Apple silicon (M1 or newer), about 1 GB of free space, and [Homebrew](https://brew.sh) to install the
video tool, `ffmpeg`.

### Let your AI do it

Use an AI app that can work with files and run commands on your Mac, such as Claude Code, Codex or Cursor. A chat in a
browser tab can't do this part. Paste this, with your own last line:

```text
Get Bloody Ads from https://github.com/isacssw/bloody-ads.git and set it up.
Read AGENTS.md and skills/bloody-ads/SKILL.md, and work the way they say.
Then make me an ad: [what you sell, who it's for, and what they should see]
```

### Or do it yourself

In Terminal:

```sh
brew install ffmpeg
git clone https://github.com/isacssw/bloody-ads.git && cd bloody-ads
./bloody-ads setup              # a 124 MB download, kept in this folder
./bloody-ads render less_time   # your first finished ad, in seconds
open out/less_time              # stills and videos in three shapes
```

Setup and that first ad use about 450 MB: the toolchain in this folder and its cache in `~/.cache/blood`. Making and checking more
ads takes that to around 1 GB, and the cache keeps growing as ads change.

Then open the folder in your AI app and ask for your own ad.

## Bring your own data

You know things about your customers that no AI does: which ad sold, which one flopped, the words people use when they write to
you. Put that in a folder and your AI can start from there instead of guessing.

Make a folder for your brand inside `brands/` and drop in whatever you have. It doesn't have to be tidy, and you don't need all
of it. For an invented cup shop, it could look like this:

```text
brands/corner_cups/
  past-ads.csv       what you ran, what each sale cost (CPA), what came back (ROAS)
  winners/           pictures of the ads that did best
  brand-guide.pdf    your colours, your typefaces, what you never say
  hooks.md           opening lines that worked, and ones you want to try
  customers.md       what people told you, in their own words
```

Then tell your AI where to look:

```text
Read everything in brands/corner_cups and tell me what our best ads have in common.
Then make a new ad that builds on it, check it, and show me which of our notes you used.
```

**There's nothing to connect.** Your AI does the reading and the thinking: your folder for what worked, and
[AGENTS.md](AGENTS.md) and [the ad-making guide](skills/bloody-ads/SKILL.md) for how to work here. Bloody Ads does the making and
the checking. The checks can tell you the ad isn't broken; whether it sells, you find out by running it.

Bloody Ads doesn't send your files anywhere, but your AI app does read them, so take out customers' names and anything private
first. If you share your copy of this project, leave that folder out.

Brand packs with a set structure, and sets of winning ads to refer to, are planned for `v0.3`; for now, it's a plain
folder and your AI.

## Ads to look at and learn from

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

## Under the hood

From here on it gets technical. Your AI reads this so you don't have to.

Ads are written in [Blood](https://github.com/anomalyco/blood) and drawn on the CPU, and the same source gives the same bytes
every time. There are no templates and no editor.

```sh
./bloody-ads list
./bloody-ads contact night_train      # every canvas on one sheet, in out/night_train/
./bloody-ads story small_hours        # a film, scene by scene
./bloody-ads render sundown           # checked, then PNGs and H.264 MP4s; a long one, allow a few minutes
./bloody-ads init my_ad               # a blank still with its roles
./bloody-ads init my_film --film      # a blank film in three scenes
```

`setup` puts a pinned Blood in `.toolchain/`. A Blood you have installed yourself is neither used nor changed.

### What an ad looks like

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

### Giving it a voice

Optional, and nothing else here needs it: `setup`, `test`, `render` and the rest never ask for Python or a model.

```sh
./bloody-ads voice --setup                       # once: Kokoro, a local English voice, into .toolchain/kokoro (316 MB there)
./bloody-ads voice my_film                       # speaks ads/my_film/voice.txt, a caption to a line
./bloody-ads voice my_film --voice am_michael --speed 1.1 --scene graph
./bloody-ads voice my_film --wav recording.wav   # your own voice, in any language
./bloody-ads voice my_film --with ./my-tts       # or any program: <text file> <wav to write> <voice> <speed>
```

It writes `voice.wav` and `voice.json` (when every line and word is said) to `ads/my_film/assets/`, and says so if they do not fit
the scene or the film. Films read only those two files, so rendering and verifying speak nothing. A line is spoken once and kept in
`build/voice/` until its words, voice, speed or the model change. `b.spoken("voice", 0.6)` gives the captions, lit word by word.

### Adding 3D

Optional, and nothing else here needs it: `setup`, `test`, `check`, `render` and `verify` work without it, 3D ads included.

```sh
./bloody-ads setup --with-3d           # once: Baku, a headless Blender (203 MB to download, 810 MB on disk)
./bloody-ads 3d --status               # is it here, and does it answer?
./bloody-ads 3d my_ad --at 1.5         # one frame of each 3D scene, to look at first
./bloody-ads 3d my_ad                  # renders what changed since the last time
```

[Baku](https://github.com/anomalyco/baku) installs itself in `~/.local/share/baku`, outside this folder; one you already have is used as it is.
A scene is a script, `ads/my_ad/3d/cup.js`, and the ad lists it as a plate: a still for `b.photo("cup")`, or, with a length in seconds,
frames for `b.footage("cup", b.t)`. Type, sound and checks work on top as they do on everything else.

The frames are kept in the ad's `assets/3d/` under a hash of the script, the models it uses, size, length, rate, engine and samples. The same
question is never rendered twice, and `check` says when a scene has changed since. [The 3D guide](skills/bloody-ads/references/3d.md) has the rest,
with a way to keep a laptop cool: light the room once as a still and render only what moves.

### Proving it

```sh
./bloody-ads check        # types, then every canvas, film and soundtrack against the rules
./bloody-ads test         # every package, the vendored ones included
./bloody-ads lint
./bloody-ads verify       # everything drawn and encoded twice: the same bytes, or it fails
./bloody-ads probe        # what ffprobe says about the MP4s
```

`./bloody-ads rules` lists what the checker asks for: safe zones, contrast, size in a 390 px feed, buttons and words on top of
the product, callouts that point at nothing, reading time, flashes, hook and end card, loudness and more. It proves that
nothing it measures is broken. It cannot tell whether the idea is any good, so look at the sheets.

- **`render` runs `check` first** and writes nothing for an ad that fails. `render --no-check` draws it anyway, to look into
  the fault.
- **What an ad exempts itself from is always printed**: lettering called `Detail`, pictures meant to run off, places it
  `claim`s. A claim is also held against the pixels, so an empty one fails.
- **9:16 has a canvas for each platform**: `9x16-meta` (Stories and Reels), `9x16-tiktok` and `9x16-shorts`. Plain `9x16` keeps
  clear of all of them at once and leaves the least room. An ad lists the ones it wants, or: `./bloody-ads contact
  night_train --format 9x16-meta`.

### How it is built

| Where | What |
|---|---|
| `src/core` | rectangles, canvases and safe zones, controls, time, reels |
| `src/sound` | clips, synthesizer, step patterns, the mix |
| `src/board` | the canvas: type, pictures, shapes, groups, scenes, camera, marks |
| `src/check` | the rules, with an ad that breaks each |
| `src/host` | commands, review sheets, encoding, verifying |
| `ads/` | the ads, one small program each |
| `brands/faces` | open fonts, their licences beside them |
| `vendor/` | the CPU renderer, third-party code |

In `src/`, each layer knows only the ones above it in this table. `pkg` and `examples/` exist because the vendored tests read their files from
those paths.

## Limits

- Tested on macOS on Apple silicon. The compiler's version is pinned in `scripts/BLOOD_SHA` and the
  checksums of its archives in `scripts/setup`. Linux archives are among them, but untried.
- Byte for byte means on one machine with one ffmpeg. Another build of x264 may encode the same frames differently.
- The 9:16 safe zones are what others report for Reels, TikTok and Shorts, and plain `9x16` is the strictest edge of the
  three. None of it was measured by us, and platforms change; sources are in [`src/core/format.blood`](src/core/format.blood).
- The checker does not know what words mean: an offer whose figures do not add up, or a missing disclosure, passes.
- By itself it draws in two dimensions; 3D comes from Baku. Byte for byte then starts from the rendered frames: rendering them again on a GPU may give
  slightly other noise, so keep them with the ad. Our 3D is tried on Apple silicon only.
- Text-to-speech is optional and local: `./bloody-ads voice` speaks English with Kokoro once you have run `voice --setup`.
  For another language bring a recording or a program of your own. Kokoro is tried on Apple silicon only.
- Blood is young and so is this. Expect things to change.

## Thanks and licence

[MIT](LICENSE). Third-party code: see [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).

Scenes, sound and the way of working with agents owe much to [Bloodshot](https://github.com/anomalyco/bloodshot); no code of it
is here. Bloody Ads is independent of it and of every platform it names.
