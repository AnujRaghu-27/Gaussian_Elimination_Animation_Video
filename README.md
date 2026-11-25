# Gaussian Elimination — Educational Linear Algebra Animation

A ~5-minute, 1080p (1920 × 1080, 16:9) educational animation created with **Manim Community Edition** explaining **Gaussian Elimination** step by step for an undergraduate Linear Algebra assignment.

## Project Structure

```text
Gaussian_Elimination_Animation/
├── GaussianEliminationScene.py   # Complete editable Manim source code
├── requirements.txt              # Python dependencies
├── README.md                     # Setup and reproduction instructions
├── voiceover_script.md           # Scene-by-scene narration script with timestamps
├── storyboard.md                 # Visual and mathematical scene plan
├── assets/                       # Supporting project assets directory
└── output/
    └── GaussianElimination.mp4   # Final rendered 1080p MP4 video (silent, for voice-over)
```

## Prerequisites

- **Python 3.12** (compatible with Manim Community Edition v0.22.x)
- **FFmpeg** (video encoding)
- **TeX Live / LaTeX** (`latex` and `dvisvgm` for `MathTex` equations)
- **Cairo & Pango** (vector graphics and text layout)

### macOS Installation (Homebrew)

```bash
brew install ffmpeg cairo pango pkg-config texlive
```

## Setup & Dependency Installation

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

Verify Manim and NumPy:

```bash
python -c "import manim, numpy; print(manim.__version__, numpy.__version__)"
```

## Render the Video

Render the final **1080p (1920 × 1080, 60 fps)** MP4 directly to `output/GaussianElimination.mp4` without leaving preview or draft MP4 files in the project:

```bash
mkdir -p output
.venv/bin/manim -qh --media_dir /tmp/manim_build -o GaussianElimination.mp4 GaussianEliminationScene.py GaussianEliminationAnimation
cp /tmp/manim_build/videos/GaussianEliminationScene/1080p60/GaussianElimination.mp4 output/GaussianElimination.mp4
rm -rf /tmp/manim_build
```

### Preview the Final Video (macOS)

```bash
open output/GaussianElimination.mp4
```

## Mathematical Problem Solved

System of linear equations:

$$
x + y + z = 6, \qquad 2x + y + 3z = 13, \qquad x + 2y + z = 8
$$

Solution:

$$
x = 1, \quad y = 2, \quad z = 3
$$
