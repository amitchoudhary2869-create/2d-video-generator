import os
import argparse
from pathlib import Path
from moviepy import ImageClip, AudioFileClip, concatenate_videoclips

def render_video(
    image_folder,
    output_file,
    audio_file=None,
    scene_duration=5,
    fps=24
):
    image_folder = Path(image_folder)

    images = sorted([
        p for p in image_folder.iterdir()
        if p.suffix.lower() in [".png", ".jpg", ".jpeg"]
    ])

    if not images:
        raise ValueError("No scene images found!")

    clips = []

    for image in images:
        clip = (
            ImageClip(str(image))
            .with_duration(scene_duration)
            .resized(height=1080)
            .with_position("center")
        )

        clips.append(clip)

    video = concatenate_videoclips(clips, method="compose")

    video = video.resized((1920, 1080))

    if audio_file and os.path.exists(audio_file):
        audio = AudioFileClip(audio_file)
        video = video.with_audio(audio)

    video.write_videofile(
        output_file,
        fps=fps,
        codec="libx264",
        audio_codec="aac"
    )

    video.close()
    print(f"Video created: {output_file}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="2D Video Generator"
    )

    parser.add_argument("--images", required=True)
    parser.add_argument("--output", default="final_video.mp4")
    parser.add_argument("--audio", default=None)
    parser.add_argument("--duration", type=float, default=5)
    parser.add_argument("--fps", type=int, default=24)

    args = parser.parse_args()

    render_video(
        args.images,
        args.output,
        args.audio,
        args.duration,
        args.fps
    )
