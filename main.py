#!/usr/bin/env python3
"""Best AI Video Formula for Animation - writes one formula text.

Stdlib only. Writes to $MAKEFUN_OUTPUT_DIR first, then /output/entry.txt,
then the script's own directory as a last fallback. Each target is tried
inside its own try/except OSError, so one unwritable target never blocks
the others. Never touches the /output directory itself.
"""

import os

TEXT = (
    "LOCK-3 FORMULA: AI animation that survives S2. "
    "TEMPLATE: '[CHAR]+[ACTION]+[PLACE/LIGHT]+[CAMERA]+[STYLE]+[MOTION]'. "
    "WORKFLOW: 1) Sheet (look, palette, outfit, 3 angles)+ref image. "
    "2) Seed 4242 locked; paste sheet verbatim+ref into every prompt. "
    "3) Freeze S1 best frame as next ref. 4) Voice first, picture to voice. "
    "5) QC: same face/eyes/scarf in 3 frames or regen. "
    "TOOLS: Pika/Kling, ElevenLabs one voice/character, CapCut+DaVinci. "
    "SETTINGS: 9:16, 24fps, Pixar 3D, warm light, motion 4/10, slow push-in. "
    "CHARACTER: Milo=small orange tabby, big green eyes, blue knitted scarf - "
    "same words+seed+ref every scene. "
    "SOUND: Milo's meow-voice only; rain -18dB; piano 60bpm C-major; same mix always. "
    "MILO: S1 walks alone in rain, lantern unlit, grey-blue. "
    "S2 lantern ignites warm gold, rain turns to sparkles, close-up eyes. "
    "S3 shares light with friends under one umbrella, wide shot, warm glow. "
    "CARRY-OVER: last frame+sheet+seed+voice ID travel on; "
    "change only action/light - never character, voice, style."
)


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    )
    data = TEXT.encode("utf-8")
    for path in targets:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "wb") as f:
                f.write(data)
            try:
                os.chmod(path, 0o644)
            except OSError:
                pass
        except OSError:
            continue


if __name__ == "__main__":
    main()
