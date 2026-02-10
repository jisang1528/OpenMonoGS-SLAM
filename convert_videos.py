import argparse
from pathlib import Path
import subprocess


def convert_one(src: Path, dst: Path) -> None:
    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        str(src),
        "-c:v",
        "libx264",
        "-profile:v",
        "high",
        "-level",
        "4.1",
        "-pix_fmt",
        "yuv420p",
        "-c:a",
        "aac",
        "-b:a",
        "128k",
        str(dst),
    ]
    subprocess.run(cmd, check=True)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Convert MP4 files to H.264 (browser-friendly) using ffmpeg."
    )
    parser.add_argument("input", help="Input file or directory")
    parser.add_argument(
        "--suffix",
        default=".h264.mp4",
        help="Output suffix to append to the stem (default: .h264.mp4)",
    )
    parser.add_argument(
        "--glob",
        default="*.mp4",
        help="Glob for directory input (default: *.mp4)",
    )
    args = parser.parse_args()

    src_path = Path(args.input)
    if src_path.is_dir():
        files = sorted(src_path.glob(args.glob))
        if not files:
            raise SystemExit(f"No files matched {args.glob} in {src_path}")
        for src in files:
            if src.name.endswith(args.suffix):
                continue
            dst = src.with_name(src.stem + args.suffix)
            if dst.exists():
                continue
            print(f"Converting {src} -> {dst}")
            convert_one(src, dst)
    else:
        if not src_path.exists():
            raise SystemExit(f"File not found: {src_path}")
        dst = src_path.with_name(src_path.stem + args.suffix)
        print(f"Converting {src_path} -> {dst}")
        convert_one(src_path, dst)


if __name__ == "__main__":
    main()
