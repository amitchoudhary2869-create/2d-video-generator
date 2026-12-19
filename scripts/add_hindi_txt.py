from PIL import Image, ImageDraw, ImageFont
import argparse
from pathlib import Path

def create_hindi_text(
    text,
    font_path,
    output_path,
    font_size=72,
    width=1920,
    height=1080
):
    font_file = Path(font_path)

    if not font_file.exists():
        raise FileNotFoundError(
            f"Font not found: {font_path}"
        )

    image = Image.new(
        "RGBA",
        (width, height),
        (0, 0, 0, 0)
    )

    draw = ImageDraw.Draw(image)

    font = ImageFont.truetype(
        str(font_file),
        font_size
    )

    bbox = draw.textbbox(
        (0, 0),
        text,
        font=font,
        stroke_width=2
    )

    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    x = (width - text_width) // 2 - bbox[0]
    y = (height - text_height) // 2 - bbox[1]

    draw.text(
        (x, y),
        text,
        font=font,
        fill="white",
        stroke_width=2,
        stroke_fill="black"
    )

    image.save(output_path)

    print(f"Hindi text image saved: {output_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()

    parser.add_argument("--text", required=True)
    parser.add_argument("--font", required=True)
    parser.add_argument(
        "--output",
        default="hindi_title.png"
    )
    parser.add_argument(
        "--size",
        type=int,
        default=72
    )

    args = parser.parse_args()

    create_hindi_text(
        args.text,
        args.font,
        args.output,
        args.size
    )
