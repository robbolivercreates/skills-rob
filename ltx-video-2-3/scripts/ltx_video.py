#!/usr/bin/env python3
"""LTX Video 2.3 CLI — Generate videos via fal.ai API.

Usage:
    python ltx_video.py text "prompt" [options]
    python ltx_video.py image "prompt" --image URL [options]
    python ltx_video.py audio --audio URL [options]
    python ltx_video.py extend --video URL [options]
    python ltx_video.py retake "prompt" --video URL [options]

Requires: FAL_KEY environment variable set.
Install: pip install fal-client
"""

import argparse
import json
import os
import sys
import time
import urllib.request

def ensure_fal_client():
    try:
        import fal_client
        return fal_client
    except ImportError:
        print("Installing fal-client...")
        import subprocess
        subprocess.check_call([sys.executable, "-m", "pip", "install", "fal-client", "-q"])
        import fal_client
        return fal_client


def download_video(url: str, output_path: str) -> str:
    """Download video from URL to local file."""
    print(f"Downloading to {output_path}...")
    urllib.request.urlretrieve(url, output_path)
    size_mb = os.path.getsize(output_path) / (1024 * 1024)
    print(f"Saved: {output_path} ({size_mb:.1f} MB)")
    return output_path


def generate(endpoint: str, args: dict, output: str | None = None):
    """Submit generation request and wait for result."""
    fal_client = ensure_fal_client()

    if not os.environ.get("FAL_KEY"):
        print("Error: FAL_KEY environment variable not set.")
        print("Get your key at https://fal.ai/dashboard/keys")
        sys.exit(1)

    # Filter None values
    args = {k: v for k, v in args.items() if v is not None}

    print(f"Endpoint: {endpoint}")
    print(f"Parameters: {json.dumps(args, indent=2)}")
    print("Generating...")

    start = time.time()

    def on_queue_update(update):
        if hasattr(update, 'status'):
            if update.status == "IN_QUEUE":
                print(f"  Queue position: {getattr(update, 'queue_position', '?')}")
            elif update.status == "IN_PROGRESS":
                if hasattr(update, 'logs') and update.logs:
                    for log in update.logs:
                        print(f"  {log.message}")

    result = fal_client.subscribe(endpoint, arguments=args, with_logs=True, on_queue_update=on_queue_update)

    elapsed = time.time() - start
    video = result.get("video", {})

    print(f"\nDone in {elapsed:.1f}s")
    print(f"URL: {video.get('url', 'N/A')}")
    print(f"Resolution: {video.get('width', '?')}x{video.get('height', '?')}")
    print(f"Duration: {video.get('duration', '?')}s @ {video.get('fps', '?')}fps")
    print(f"Frames: {video.get('num_frames', '?')}")

    if output and video.get("url"):
        download_video(video["url"], output)

    return result


def main():
    parser = argparse.ArgumentParser(description="LTX Video 2.3 CLI")
    sub = parser.add_subparsers(dest="mode", required=True)

    # --- text-to-video ---
    p_text = sub.add_parser("text", help="Text-to-video generation")
    p_text.add_argument("prompt", help="Video description")
    p_text.add_argument("-d", "--duration", type=int, default=6, choices=[6,8,10,12,14,16,18,20])
    p_text.add_argument("-r", "--resolution", default="1080p", choices=["1080p","1440p","2160p"])
    p_text.add_argument("-a", "--aspect", default="16:9", choices=["16:9","9:16"])
    p_text.add_argument("--fps", type=int, default=25, choices=[24,25,48,50])
    p_text.add_argument("--no-audio", action="store_true", help="Disable audio generation")
    p_text.add_argument("--fast", action="store_true", help="Use fast endpoint")
    p_text.add_argument("-o", "--output", help="Save video to file path")

    # --- image-to-video ---
    p_img = sub.add_parser("image", help="Image-to-video generation")
    p_img.add_argument("prompt", help="Motion/action description")
    p_img.add_argument("--image", required=True, help="Start image URL")
    p_img.add_argument("--end-image", help="End image URL (for transitions)")
    p_img.add_argument("-d", "--duration", type=int, default=6, choices=[6,8,10,12,14,16,18,20])
    p_img.add_argument("-r", "--resolution", default="1080p", choices=["1080p","1440p","2160p"])
    p_img.add_argument("-a", "--aspect", default="auto", choices=["auto","16:9","9:16"])
    p_img.add_argument("--fps", type=int, default=25, choices=[24,25,48,50])
    p_img.add_argument("--no-audio", action="store_true")
    p_img.add_argument("--fast", action="store_true")
    p_img.add_argument("-o", "--output", help="Save video to file path")

    # --- audio-to-video ---
    p_audio = sub.add_parser("audio", help="Audio-to-video generation")
    p_audio.add_argument("--audio", required=True, help="Audio file URL (2-20s)")
    p_audio.add_argument("--prompt", help="Visual description (required if no --image)")
    p_audio.add_argument("--image", help="First frame image URL")
    p_audio.add_argument("--guidance", type=float, help="Guidance scale (1-50, default 5/9)")
    p_audio.add_argument("-o", "--output", help="Save video to file path")

    # --- extend-video ---
    p_ext = sub.add_parser("extend", help="Extend existing video")
    p_ext.add_argument("--video", required=True, help="Video URL to extend")
    p_ext.add_argument("--prompt", help="What happens in extension")
    p_ext.add_argument("-d", "--duration", type=float, default=5, help="Extension duration (1-20s)")
    p_ext.add_argument("--direction", default="end", choices=["start","end"], help="Extend from start or end")
    p_ext.add_argument("--context", type=float, help="Seconds of input used as context")
    p_ext.add_argument("-o", "--output", help="Save video to file path")

    # --- retake-video ---
    p_ret = sub.add_parser("retake", help="Replace video segment")
    p_ret.add_argument("prompt", help="New prompt for segment")
    p_ret.add_argument("--video", required=True, help="Video URL")
    p_ret.add_argument("--start", type=float, default=0, help="Start time (0-20s)")
    p_ret.add_argument("-d", "--duration", type=float, default=5, help="Duration to retake (2-20s)")
    p_ret.add_argument("--retake-mode", default="replace_audio_and_video",
                       choices=["replace_audio","replace_video","replace_audio_and_video"])
    p_ret.add_argument("-o", "--output", help="Save video to file path")

    args = parser.parse_args()

    if args.mode == "text":
        variant = "fast" if args.fast else ""
        endpoint = f"fal-ai/ltx-2.3/text-to-video{'/fast' if variant else ''}"
        if args.duration > 10 and not args.fast:
            print("Warning: Duration >10s requires --fast endpoint. Switching to fast.")
            endpoint = "fal-ai/ltx-2.3/text-to-video/fast"
        generate(endpoint, {
            "prompt": args.prompt,
            "duration": args.duration,
            "resolution": args.resolution,
            "aspect_ratio": args.aspect,
            "fps": args.fps,
            "generate_audio": not args.no_audio,
        }, args.output)

    elif args.mode == "image":
        variant = "fast" if args.fast else ""
        endpoint = f"fal-ai/ltx-2.3/image-to-video{'/fast' if variant else ''}"
        if args.duration > 10 and not args.fast:
            print("Warning: Duration >10s requires --fast endpoint. Switching to fast.")
            endpoint = "fal-ai/ltx-2.3/image-to-video/fast"
        generate(endpoint, {
            "image_url": args.image,
            "prompt": args.prompt,
            "end_image_url": args.end_image,
            "duration": args.duration,
            "resolution": args.resolution,
            "aspect_ratio": args.aspect,
            "fps": args.fps,
            "generate_audio": not args.no_audio,
        }, args.output)

    elif args.mode == "audio":
        if not args.prompt and not args.image:
            print("Error: --prompt or --image is required for audio-to-video")
            sys.exit(1)
        generate("fal-ai/ltx-2.3/audio-to-video", {
            "audio_url": args.audio,
            "prompt": args.prompt,
            "image_url": args.image,
            "guidance_scale": args.guidance,
        }, args.output)

    elif args.mode == "extend":
        generate("fal-ai/ltx-2.3/extend-video", {
            "video_url": args.video,
            "prompt": args.prompt,
            "duration": args.duration,
            "mode": args.direction,
            "context": args.context,
        }, args.output)

    elif args.mode == "retake":
        generate("fal-ai/ltx-2.3/retake-video", {
            "video_url": args.video,
            "prompt": args.prompt,
            "start_time": args.start,
            "duration": args.duration,
            "retake_mode": args.retake_mode,
        }, args.output)


if __name__ == "__main__":
    main()
