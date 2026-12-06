#!/usr/bin/env python3
"""Best AI Video Formula for Animation -- lock character, sound and quality.

Writes one compact, repeatable formula for AI animation video to
/output/entry.txt, where the sealed scorer reads it.

Coverage: the formula pins a character sheet + reference image, a
prompt template, a 6-step pipeline (stills -> video -> voice -> edit),
a character lock, a sound lock, quality specs, three scenes and a
carry-over rule -- so the same prompt formula reproduces the same
look, voice and grade across every scene.

The formula is fixed text: no randomness, no clock, no network, no
model calls, no file reads besides this source. The program is
deterministic, so both graded runs produce the same file.
"""

import os

# The bounty gate: the entry must be 1-1000 characters.
MAX_CHARS = 1000

FORMULA = "FORMULA: Milo the Orange Cat and the Rain Lantern. SHEET: Milo=small orange tabby, big green eyes, blue knitted scarf; paste sheet+ref milo.png in every prompt. TEMPLATE: '[sheet], [action], Pixar-style 3D, soft warm light, 9:16, 24fps, seed 42, --cref milo.png'. STEPS: 1) sheet+ref; 2) 3 scene prompts; 3) Midjourney stills, seed 42; 4) Kling img2vid, 5s, 24fps, motion 5; 5) ElevenLabs voices; 6) CapCut edit, grade once. CHAR LOCK: same sheet+seed 42+ref every scene; reject frames where scarf/eyes drift. SOUND LOCK: Milo=one warm ElevenLabs voice; soft rain loop; gentle piano, 60bpm track; meow=same voice clip. QUALITY: 9:16 1080x1920, 24fps, Pixar 3D only, soft warm light, motion 5, no cuts in a scene. S1: Milo walks alone in gentle rain, lantern unlit. S2: lantern lights warm gold, rain turns to sparkles. S3: Milo shares light with friends under one big umbrella. CARRY-OVER: end each scene on frame starting next; reuse last frame as next ref; keep seed, voice, piano, grade fixed."


def validate_entry() -> None:
    if not 1 <= len(FORMULA) <= MAX_CHARS:
        raise SystemExit(f"formula must be 1-{MAX_CHARS} characters")
    if FORMULA != FORMULA.strip():
        raise SystemExit("formula must not have leading or trailing whitespace")
    if "\n" in FORMULA:
        raise SystemExit("formula must be one line")


def write_entry(path: str, text: str) -> int:
    """Write text to path, chmod it world-readable, and read it back.

    The grader collects outputs as another user, so the file must be
    readable by everyone. Read-back verifies the file holds exactly
    the text, within the character gate, before we report success.
    Returns the verified character count.
    """
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != text or not 1 <= len(written) <= MAX_CHARS:
        raise SystemExit(f"verification failed for {path}")
    return len(written)


def main() -> None:
    validate_entry()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    written_chars = write_entry(path, FORMULA)
    print(f"wrote {written_chars} characters to {path}")


if __name__ == "__main__":
    main()
