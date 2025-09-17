# Suki Live V6 — Test Environment

**What it does:** Text → espeak-ng (WAV) → SadTalker (portrait + audio) → lip-synced MP4.  
No TikTok/RTMP yet; this is a clean TEST setup.

## Quick start (new VM)
```bash
git clone <THIS_REPO_URL> SadTalker
cd SadTalker
bash setup_new_vm.sh
bash run_test_render.sh "Mic check — Suki online."
# optional: python mini_test_ui.py

md
