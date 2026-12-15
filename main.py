import os
import stat

ENTRY = """ONE FORMULA, SAME FACE
Lock three blocks verbatim; change only the scene. Rewrite the face, recast the actor.

FACE: Maya, 34, Indonesian woman, oval face, strong jaw, mole on left cheek, dark-brown eyes, straight black bob, blunt bangs, one gold hoop, left ear only.
STYLE: 35mm film photo, Portra 400 grain, muted teal-and-amber grade, shallow depth of field.
LIGHT: soft window light from camera-left, gentle shadows, catchlights in eyes.

TEMPLATE: [FACE], wearing [OUTFIT], [ACTION] in [SCENE], [STYLE], [LIGHT], same person, consistent character. Same seed + character reference every time.

Maya, three scenes:
1. Yellow raincoat, buying mangoes, wet Jakarta market at dawn.
2. Navy blazer, pointing at a chart, glass office, city behind her.
3. Red kebaya, reading by a train window, rice fields passing.

CHECK: Mole still left? Bangs blunt? One hoop only? Light still from left? Fail one, reroll the seed; never touch FACE. Save the first keeper as master; swap one slot per image.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
