"""Render a five-second, still-based camera push-in with FFmpeg."""

from __future__ import annotations

import argparse
import shutil
import subprocess
from pathlib import Path

from PIL import Image


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path, help="Source PNG")
    parser.add_argument("output", type=Path, help="Destination MP4")
    args = parser.parse_args()

    try:
        from imageio_ffmpeg import get_ffmpeg_exe

        ffmpeg = get_ffmpeg_exe()
    except ImportError:
        ffmpeg = shutil.which("ffmpeg")
        if not ffmpeg:
            raise SystemExit("Install imageio-ffmpeg or make ffmpeg available on PATH")

    with Image.open(args.input) as image:
        width, height = image.size
    args.output.parent.mkdir(parents=True, exist_ok=True)
    frames = 5 * 24
    zoom = (
        f"zoompan=z='1+0.035*on/{frames - 1}'"
        f":x='iw/2-(iw/zoom/2)-iw*0.008*on/{frames - 1}'"
        f":y='ih/2-(ih/zoom/2)+ih*0.006*on/{frames - 1}'"
        f":d={frames}:s={width}x{height}:fps=24"
    )
    command = [
        ffmpeg,
        "-y",
        "-loop", "1",
        "-framerate", "24",
        "-i", str(args.input),
        "-vf", zoom,
        "-t", "5",
        "-an",
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-movflags", "+faststart",
        str(args.output),
    ]
    subprocess.run(command, check=True)
    print(f"Rendered a five-second 24 fps camera push-in to {args.output}")


if __name__ == "__main__":
    main()
