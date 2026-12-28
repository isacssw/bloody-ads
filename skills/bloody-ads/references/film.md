# Films: scenes, camera, words, sound

```blood
priv const BPM: f32 = 100.0
priv fn reel() -> core.Reel {
    let r = core.Reel.new()
    r.cut("alarm", .Hook, core.beat(BPM, 6.0))
    r.join("graph", .Body, core.beat(BPM, 8.0), .Zoom, 0.6)
    r.join("call", .Cta, core.beat(BPM, 8.0), .Dissolve, 0.5)
    r
}
```
In `about()`: `film: .Some(board.Film { reel: move r, poster: end - 0.8, fps: 30, shutter: 0.0 })`, with `end = r.seconds()` read
before the move. `shutter: 0.5` blurs movement as a camera does and makes moving frames several times slower to draw.

## Scenes

`b.play(reel()) { mut b, s => match s.name { "alarm" => alarm(mut b), .. } }` draws the scene that is on, and both while one gives way.
Every scene fills the canvas itself. Inside, `b.t` counts from the start of the scene, and `s: core.Now` has `name index act t length
enter leave k() left()`.

Joins, each `over` seconds taken from the new scene: `.Cut`, `.Dissolve`, `.Dip { color }`, `.Push { x, y }`, `.Cover { x, y }`, `.Wipe { x, y }`,
`.Iris { x, y }` (a point, in fractions), `.Zoom`, `.Whip { x, y }`, `.Free` (both drawn; move them yourself by `s.leave` and `s.enter`).
`x: -1.0` travels left. A cut is the default for a reason: use a join where it says something, and seldom two kinds more than that.

A thing that stays while scenes change (a clock, a logo) is drawn after `b.play`, on top, from the film's own time.

`r.at("graph")` is the second a scene begins (a misspelt name is no number, and `check` says so for sounds), `r.act(.Hook)` an act's span. Scene lengths in beats put cuts on the music.

## Camera

`b.still_camera()`, `b.close_on(rect, fill)`; `a.toward(z, k)` travels between two; `.held(t, far, seed)` is a hand, `.jolted(t, at, far)` a blow.
`b.through(camera, depth) { mut b => .. }` draws what it sees: depth 1 moves with it, 0 stays, more than 1 is in front.
Words are usually drawn outside the camera. If they are inside, keep them off the edge of `b.safe` by as much as it moves.
A camera that looks past the canvas shows what you painted there, so paint past it.

## Words that arrive

`b.arrive(role, block, color, at, board.Kinetic { how: .Rise, each: 0.07, over: 0.45, ease: .Expo, far: 0.5, gone })`.
`how`: `.Fade .Rise .Drop .Left .Right .Mask .Pop .Slam .Focus .Type`. `each` is the stagger; `gone` the second they leave. `split: .Letter` in the
type does it by letter. `arrive_by` colours by word. `kinetic.stands(block, at)` is when all of them stand: start the next thing then.

`b.captions([core.caption(from, to, "words")], type, size, room, off, on)` sets what is spoken, lit word by word.

## Sound

`fn score(_: Ad, c: core.Controls, mut m: sound.Mix)` runs once for all canvases. Leave it out for a silent track. Gains are decibels, `pan` -1..1.

- `m.bed(clip, at, gain)` music; `m.speak(clip, at, gain)` a voice, under which music ducks; `m.hit(clip, at, gain, pan)` an effect.
- Files: list `sounds: [board.SoundFile { name: "voice", file: "voice.wav", optional: true }]`, put them in `assets/`, and lay them with
  `if m.file("voice") is .Some(v) { m.speak(v, 0.6, 0.0) }`. Whatever ffmpeg reads will do. An optional one may be missing.
- Effects: `click() pop() tick(hz) key_press(seed) whoosh(s) impact() riser(s) chime([hz, ..], each) alarm()`, all `sound.`; `.room(amount, seconds)` adds a
  room. Each begins on its first sample, except `riser`, which ends on the moment: lay it that many seconds earlier.
- Music: `sound.Groove { bpm, bars, root: 57, scale: .Minor, swing }`, then
  `g.parts.push(sound.Part { voice: .Bass, steps: "1---..5-", octave: -1, from: 1, to: 4, gain: -3.0, pan })` and `g.play()`. Sixteen steps a bar; `x` strikes, `1`..`9` are notes of
  the scale, `-` holds (over bar lines too), `.` rests. Only drums take `x`. Voices: `Kick Snare Clap Hat Shaker Bass Pluck Keys Pad`. Scales: `Major Minor Dorian Pentatonic`.
- `clip.part(from, to)`, `clip.fade(rise, fall)`, `sound.silence(s)`, `a.lay(b, at, gain, pan)`.

### A voice

Write `ads/<ad>/voice.txt`: a caption to a line, whole phrases, an empty line for a longer rest. Then `./bloody-ads voice <ad>`:

| Option | |
|---|---|
| `--voice af_heart --speed 1.0` | Kokoro's English voices: `af_ am_` American, `bf_ bm_` British; a wrong name lists them. Speed 0.5 to 2 |
| `--say "..."`, `--script file` | Words from elsewhere than `voice.txt` |
| `--scene graph` | It has to fit that scene. Kept in the JSON, so `check` holds it to that from then on |
| `--as hook` | `hook.txt` to `hook.wav` and `hook.json`; one for each scene keeps cuts free |
| `--wav file` | A recording, any language. With a script its lines are spread by length: correct the seconds in the JSON by ear |
| `--with program` | Called for each line with `<text file> <wav to write> <voice> <speed>`; may write `<wav>.words`, a second to a word, one a line. `scripts/voice/say` is one, for the voices of a Mac |

It ends in 1 when the voice is longer than its scene or the film, or is cut off where `score` lays it. `check` adds the rule `script`: the voice
is older than its text. Lay sound and captions by one number, the captions after `b.play`, in the film's own time:

```blood
priv const SPEAKS: f32 = 0.6
if m.file("voice") is .Some(v) { m.speak(v, SPEAKS, 0.0) }                       // in score
b.captions(b.spoken("voice", SPEAKS), type, size, b.safe, off, on)               // in draw
```
`b.spoken` is empty while there is no voice. Keep `voice.txt`, `voice.wav` and `voice.json` with the ad: rendering reads them and speaks nothing.

The mix is mastered to -16 LUFS (`m.target`) with peaks under -1 dB. `render --mute` gives a silent track. Tie every effect to
something seen, on the same number: a `const` or `r.at(..)`, never two figures that have to agree.
