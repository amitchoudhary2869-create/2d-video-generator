import json
import argparse
from pathlib import Path


def create_scene_plan(input_file, output_file):

    with open(input_file, "r", encoding="utf-8") as file:
        story = json.load(file)

    scenes = story.get("scenes", [])

    if not scenes:
        raise ValueError("No scenes found in JSON file!")

    output = []

    output.append("# 3D CARTOON ANIMATION PRODUCTION PLAN\n")
    output.append(f"## Story: {story.get('title', 'Untitled')}\n")

    for scene in scenes:

        output.append(f"\n# Scene {scene.get('number', '?')}")
        output.append(f"## {scene.get('title', 'Untitled Scene')}\n")

        fields = [
            "duration",
            "location",
            "background",
            "characters",
            "action",
            "expressions",
            "camera",
            "dialogue",
            "narration",
            "sound_effects",
            "transition"
        ]

        for field in fields:
            value = scene.get(field, "Not specified")

            output.append(
                f"**{field.replace('_', ' ').title()}:** {value}\n"
            )

    Path(output_file).write_text(
        "\n".join(output),
        encoding="utf-8"
    )

    print(f"Scene plan created: {output_file}")


if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument("--input", required=True)
    parser.add_argument(
        "--output",
        default="scene_plan.md"
    )

    args = parser.parse_args()

    create_scene_plan(args.input, args.output)
