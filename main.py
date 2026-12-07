FORMULA_TEXT = (
    'Template: "Pixar-style 3D, Milo [ACTION], [LIGHT], 9:16, 24fps, seed 7777".\n'
    "Sheet: Milo = small orange tabby, big green eyes, blue knitted scarf. "
    "Midjourney v6.1 sheet, seed 7777, ref image every scene.\n"
    "Flow: 1) sheet 2) Runway Gen-3 Alpha img-to-video, ref + seed 7777, 4s clips "
    "3) CapCut 11.5 stitch 4) ElevenLabs voice Brian, stability 45, similarity 75; "
    "soft rain SFX; piano 72 BPM.\n"
    "Character lock: same sheet + seed 7777 + ref image every scene.\n"
    "Sound lock: one voice Brian for Milo's meow + narration; SFX soft rain only; "
    "piano 72 BPM under voice.\n"
    "Quality lock: 1080x1920, Pixar-style 3D, motion 5, static camera, no morph, "
    "soft warm light.\n"
    "S1: Milo walks alone through gentle rain, lantern unlit, muted blue.\n"
    "S2: lantern lights warm gold, rain turns to sparkles, Milo's eyes widen.\n"
    "S3: Milo shares the light with friends under one big umbrella, golden glow.\n"
    "Repeat: change only ACTION and LIGHT; never change sheet, seed, ref, voice, or style."
)


def write_entry(path):
    import os

    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA_TEXT)


def main():
    write_entry("/output/entry.txt")


if __name__ == "__main__":
    main()
