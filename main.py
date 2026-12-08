import os

# Writes the scene-locked Milo animation formula (995 chars) to entry.txt.
FORMULA = """THE MILO FORMULA: Milo the Orange Cat and the Rain Lantern

LOCK (every prompt): Milo, orange tabby, amber eyes, cream belly, red scarf; Rain Lantern, paper glow, brass handle; rainy street, teal shadows, wet stone, 2D storybook, 24fps, 16:9.

TEMPLATE: [LOCK] + Scene: [action] + Camera: [move] + Light: [glow] + Sound: [rain, paws, chime].

WORKFLOW: 1) storyboard 6 scenes; 2) lock hero frame as reference; 3) generate per scene, same seed; 4) check cat/lantern/palette vs hero; 5) re-roll failures only; 6) edit, grade, mix.

TOOLS: image model for hero frame; video model (fixed seed, motion 5/10, 5s); editor for cuts; DAW: rain bed, paw foley, lantern chime, -18 LUFS.

SCENES: 1) Milo waits, lantern dark. 2) He nudges it; first spark. 3) Glow spreads, puddles turn gold. 4) He carries it down the street. 5) Windows light. 6) Lantern blazes; Milo curls beneath it, rain hushed.

QUALITY: one palette, one seed, one hero frame — never re-describe Milo; change only action, camera, light."""


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
