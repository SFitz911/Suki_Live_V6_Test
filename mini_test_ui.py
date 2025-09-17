import os, time, glob, subprocess, shlex, uuid
import gradio as gr
BASE = os.path.dirname(__file__)
TMP = os.path.join(BASE, "tmp"); os.makedirs(TMP, exist_ok=True)
RES = os.path.join(BASE, "results"); os.makedirs(RES, exist_ok=True)
DEFAULT = os.path.join(BASE, "suki_portrait.png")

def _latest_mp4():
    vids = sorted(glob.glob(os.path.join(RES, "*.mp4")), key=os.path.getmtime)
    return vids[-1] if vids else None

def generate(text, use_default, img):
    if not text or not text.strip():
        return None, "Enter some text first."
    portrait = DEFAULT
    if not use_default and img is not None:
        portrait = os.path.join(TMP, "upload_portrait.png"); img.save(portrait)
    wav = os.path.join(TMP, f"suki_{uuid.uuid4().hex}.wav")
    tts = f'espeak-ng -v en-us -s 165 -w {shlex.quote(wav)} {shlex.quote(text)}'
    try: subprocess.run(tts, shell=True, check=True)
    except subprocess.CalledProcessError as e: return None, f"TTS failed: {e}"
    try:
        subprocess.run(["python","predict.py","--source_image",portrait,"--driven_audio",wav,"--result_dir",RES], check=True)
    except subprocess.CalledProcessError:
        try:
            subprocess.run(["python","simple_talking_head.py","--source_image",portrait,"--driven_audio",wav,"--result_dir",RES], check=True)
        except subprocess.CalledProcessError as e: return None, f"Render failed: {e}"
    video = _latest_mp4()
    return video, f"Done → {video}" if video else "No video found."

with gr.Blocks() as demo:
    gr.Markdown("# Suki – Test Mode\nType a line, render one clip. No TikTok.")
    txt = gr.Textbox(label="What should Suki say?", lines=2)
    with gr.Row():
        use_default = gr.Checkbox(value=True, label="Use default portrait (suki_portrait.png)")
        img = gr.Image(label="Or upload a portrait (optional)", type="pil")
    go = gr.Button("Generate")
    out_vid = gr.Video(label="Result"); out_msg = gr.Textbox(label="Status", interactive=False)
    go.click(fn=generate, inputs=[txt, use_default, img], outputs=[out_vid, out_msg])
demo.launch(share=True, show_api=False)
