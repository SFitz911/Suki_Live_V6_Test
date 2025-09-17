#!/usr/bin/env bash
set -euo pipefail

# --- System deps (Debian/Ubuntu) ---
sudo apt-get update -y
sudo apt-get install -y python3-pip ffmpeg espeak-ng git

# --- Python base ---
python3 -m pip install --upgrade pip wheel setuptools

# --- Try GPU wheels first (CUDA 12.1); fall back to CPU wheels if GPU not present ---
if command -v nvidia-smi >/dev/null 2>&1; then
  python3 -m pip install torch==2.4.1 torchvision==0.19.1 torchaudio==2.4.1 \
    --index-url https://download.pytorch.org/whl/cu121
else
  python3 -m pip install torch==2.4.1 torchvision==0.19.1 torchaudio==2.4.1 \
    --index-url https://download.pytorch.org/whl/cpu
fi

# --- Common libs used by SadTalker demos ---
python3 -m pip install pillow numpy imageio-ffmpeg opencv-python

# --- Optional Gradio for Test UI ---
python3 -m pip install gradio==4.36.1

echo "=== Torch sanity ==="
python3 - << 'PY'
import torch, platform
print("Python:", platform.python_version())
print("Torch:", torch.__version__)
print("CUDA available:", torch.cuda.is_available())
print("Device count:", torch.cuda.device_count())
if torch.cuda.is_available(): print("Device 0:", torch.cuda.get_device_name(0))
PY

echo "✅ Setup complete. Try: bash run_test_render.sh \"Hello from the new VM.\""
