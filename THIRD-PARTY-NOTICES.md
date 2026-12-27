# Work by others in this repository

Bloody Ads is under the [MIT licence](LICENSE). It holds the following, each under its own.

| From | What of it | Licence | Text |
|---|---|---|---|
| Napkin Canvas, 908a09f | `vendor/gfx`, `ras`, `ot`, `pix`, `breaks`: the CPU renderer, unmodified | MIT | [`LICENSE-napkin-canvas`](vendor/LICENSE-napkin-canvas) |
| [Skia](https://skia.org) milestone 157 | Paths, strokes, drawing, line metrics | BSD 3-Clause | [`gfx`](vendor/gfx/LICENSE-THIRD-PARTY), [`ras`](vendor/ras/LICENSE-THIRD-PARTY), [`pix`](vendor/pix/LICENSE-THIRD-PARTY), [`ot`](vendor/ot/LICENSE-THIRD-PARTY) |
| [HarfBuzz](https://github.com/harfbuzz/harfbuzz) 14.5.1 | Shaping, OpenType tables | Old MIT | [`ot`](vendor/ot/LICENSE-THIRD-PARTY) |
| [FreeType](https://freetype.org) 2.13.2 | Hinting. Portions of this software are copyright © 1996-2023 The FreeType Project (www.freetype.org). All rights reserved | FreeType License | [`ras`](vendor/ras/LICENSE-THIRD-PARTY) |
| [ICU](https://github.com/unicode-org/icu) 78 and the [Unicode Character Database](https://www.unicode.org/ucd/) | Where lines and words break | Unicode License v3, ICU License | [`breaks`](vendor/breaks/LICENSE-THIRD-PARTY) |
| [libjpeg-turbo](https://libjpeg-turbo.org) | Parts of the JPEG reader. This software is based in part on the work of the Independent JPEG Group | BSD 3-Clause, IJG | [`pix`](vendor/pix/LICENSE-THIRD-PARTY) |
| Anybody, Bricolage Grotesque, Figtree, Fraunces, Geist Mono, Inter, Young Serif | The fonts in `brands/faces` | SIL Open Font License 1.1 | `*-OFL.txt` beside each |
| [Familjen Grotesk](https://github.com/Familjen-Sthlm/Familjen-Grotesk) | A font the vendored tests read | SIL Open Font License 1.1 | [`OFL.txt`](examples/tideline/fonts/OFL.txt) |

[vendor/THIRD-PARTY-NOTICES.md](vendor/THIRD-PARTY-NOTICES.md) is Napkin Canvas's own list, kept as it came; it speaks of folders that are
not here. [Blood](https://github.com/anomalyco/blood) (MIT) and its packages `brotli` and `image` are fetched, not kept here, but are part
of a program built with them.

`./bloody-ads voice --setup`, and only that, fetches [Kokoro](https://huggingface.co/hexgrad/Kokoro-82M) (Apache 2.0),
[kokoro-onnx](https://github.com/thewh1teagle/kokoro-onnx) (MIT) and what it needs, among it phonemizer and eSpeak NG (GPL 3.0). They run as
a program of their own; nothing of them is here or in a film.

`./bloody-ads setup --with-3d`, and only that, fetches [Baku](https://github.com/anomalyco/baku), with Blender inside it (both GPL 3.0). It runs as a program of its
own; nothing of it is here, and the licence is about the program, not about the pictures it renders.
