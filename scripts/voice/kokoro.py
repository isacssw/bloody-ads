"""Says one line with Kokoro: kokoro.py <text file> <wav to write> <voice> <speed>

Beside the WAV it writes <wav>.words, the second each word begins, one to a line. Any program that takes the
same arguments can stand in for this one: ./bloody-ads voice <ad> --with <program>.
"""

import sys
import wave
from pathlib import Path

import numpy as np
import onnxruntime
from kokoro_onnx import Kokoro

HOME = Path(__file__).resolve().parents[2] / ".toolchain" / "kokoro"
# American and British English; the other voices need a pronunciation this does not bring.
LANGS = {"a": "en-us", "b": "en-gb"}


def word_starts(words, sounds, spoken):
    """Where each written word begins among the phonemes. `sounds` is each word pronounced by itself."""
    begins = [i for i, p in enumerate(spoken) if p.phoneme != " " and (i == 0 or spoken[i - 1].phoneme == " ")]
    if len(begins) != len(words):
        # "3:07" is one word written and three spoken; "of the" may be the reverse. Go by length, and
        # settle on a beginning nearby.
        sizes = [max(1, len(s.replace(" ", ""))) for s in sounds]
        heard = [i for i, p in enumerate(spoken) if p.phoneme != " "]
        guess = [heard[min(len(heard) - 1, sum(sizes[:n]) * len(heard) // sum(sizes))] for n in range(len(words))]
        begins = [min((b for b in begins if abs(b - g) <= 2), key=lambda b: abs(b - g), default=g) for g in guess]
    return [spoken[i].start for i in begins]


def main(text_file, out, voice, speed):
    text = Path(text_file).read_text(encoding="utf-8").strip()
    onnxruntime.set_default_logger_severity(3)
    kokoro = Kokoro(str(HOME / "kokoro-v1.0.fp16.onnx"), str(HOME / "voices-v1.0.bin"))
    voice = voice or "af_heart"
    english = [v for v in kokoro.get_voices() if v[0] in LANGS]
    if voice not in english:
        sys.exit(f'kokoro: no English voice "{voice}"; there are {", ".join(english)}')
    lang = LANGS[voice[0]]
    audio, rate, spoken = kokoro.create_timed(text, voice=voice, speed=float(speed), lang=lang)
    with wave.open(out, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes((np.clip(audio, -1, 1) * 32767).round().astype("<i2").tobytes())
    words = text.split()
    sounds = [kokoro.tokenizer.phonemize(w, lang) for w in words]
    Path(out + ".words").write_text("".join(f"{s:.3f}\n" for s in word_starts(words, sounds, spoken)))


if __name__ == "__main__":
    main(*sys.argv[1:5])
