# Accent Conversion

A lightweight proof of concept for English accent conversion using pretrained speech recognition and voice-conditioned speech synthesis models.

The objective is to improve pronunciation and intelligibility while preserving the speaker's words, grammatical choices, and vocal identity as closely as possible.

Unlike conventional speech correction systems, this project does not intentionally correct grammar or rewrite sentences.

## Architecture

```text
Original speech
      |
      v
Whisper (speech recognition)
      |
      v
Transcript (verbatim where possible)
      |
      v
XTTS v2 (voice-conditioned synthesis)
      |
      v
Reconstructed speech
```

The initial implementation uses faster-whisper for transcription and Coqui XTTS v2 for speech synthesis, with the original recording serving as the speaker reference.

No additional model training is required.

## Environment

The initial prototype was developed and successfully executed on Fedora Linux using Python 3.14 and CPU-only PyTorch.

Exact package versions are recorded in `requirements-lock.txt`.

## Installation

Create and activate a Python virtual environment:

```bash
python3.14 -m venv .venv
source .venv/bin/activate
```

Install the CPU-only PyTorch dependencies:

```bash
pip install torch torchaudio torchcodec \
    --index-url https://download.pytorch.org/whl/cpu
```

Install the remaining dependencies:

```bash
pip install -r requirements-lock.txt \
    --extra-index-url https://download.pytorch.org/whl/cpu
```

FFmpeg is also required. Model weights are downloaded on first use.

## Usage

Prepare a short audio recording:

```bash
ffmpeg -i input.wav -t 30 -ar 16000 -ac 1 input_16k.wav
```

The accompanying Jupyter notebook demonstrates the transcription and synthesis pipeline.

For memory-constrained systems, run transcription and synthesis in separate Python processes.

### Standalone speech synthesis

The `syn.py` script generates speech from a text file using an existing audio recording as the speaker reference.

Prepare a plain-text transcript (`transcript.txt`) containing the words spoken in the original recording. Preserve the original wording and grammatical constructions, even if they contain errors.

Run:

```bash
python syn.py transcript.txt input.wav output.wav
```

Arguments:

| Argument | Description |
|---|---|
| `transcript.txt` | UTF-8 text containing the original spoken words |
| `input.wav` | Reference audio used for speaker conditioning |
| `output.wav` | Generated audio (optional; defaults to `output.wav`) |

The script runs entirely on the CPU. Model weights are downloaded automatically on first use and cached locally.

Running synthesis as a standalone process is recommended for memory-constrained systems, as it avoids keeping both Whisper and XTTS in memory simultaneously.

To listen to the generated recording on Linux:

```bash
ffplay -nodisp -autoexit output.wav
```

The transcript may be generated using the accompanying Jupyter notebook or prepared manually. Manual verification is recommended when preserving the exact wording is important.

## Current limitations

- Speech recognition may inadvertently change words or grammatical constructions.
- Speaker identity and accent preservation are not independently controlled.
- The output is reconstructed speech rather than a minimally edited version of the original waveform.
- Original timing, emotion, and prosody may change.
- CPU inference can require substantial RAM and processing time.

## Responsible use

Use recordings for which you have appropriate permission. This project is intended for pronunciation enhancement and speech research, not impersonation.

Third-party models and dependencies remain subject to their respective licenses.
