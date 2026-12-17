import os
import argparse
from pathlib import Path

os.environ["OMP_NUM_THREADS"] = "2"
os.environ["MKL_NUM_THREADS"] = "2"

import torch

torch.set_num_threads(2)
torch.set_num_interop_threads(1)


def main():
    parser = argparse.ArgumentParser(
        description="Generate speaker-conditioned English speech."
    )

    parser.add_argument("text", help="Input transcript (.txt)")
    parser.add_argument("reference", help="Reference audio (.wav)")
    parser.add_argument(
        "output", nargs="?", default="output.wav",
        help="Output audio (default: output.wav)"
    )

    args = parser.parse_args()

    text = Path(args.text).read_text(encoding="utf-8").strip()

    if not text:
        parser.error("The transcript is empty.")

    if not Path(args.reference).is_file():
        parser.error("Reference audio file not found.")

    print("Importing TTS...", flush=True)
    from TTS.api import TTS

    print("Loading model...", flush=True)
    tts = TTS(
        "tts_models/multilingual/multi-dataset/xtts_v2"
    ).to("cpu")

    print("Model loaded.", flush=True)
    print("Generating speech...", flush=True)

    with torch.inference_mode():
        tts.tts_to_file(
            text=text,
            speaker_wav=args.reference,
            language="en",
            file_path=args.output
        )

    print(f"Finished: {args.output}", flush=True)


if __name__ == "__main__":
    main()
