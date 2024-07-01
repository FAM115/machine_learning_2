import subprocess

import modal

comfyui_image = (
    modal.Image.debian_slim(python_version="3.11")
    .apt_install("git", "curl")
    .run_commands(
        "cd /root && git init .",
        "cd /root && git clone https://github.com/comfyanonymous/ComfyUI",
        "cd /root/ComfyUI && pip install xformers!=0.0.18 -r requirements.txt --extra-index-url https://download.pytorch.org/whl/cu121",
        "cd /root/ComfyUI/custom_nodes && git clone https://github.com/ltdrdata/ComfyUI-Manager.git",
    )
    .pip_install("httpx", "tqdm", "websocket-client")
    .run_commands(
        "cd /root/ComfyUI/models/checkpoints && curl -L -O https://huggingface.co/stabilityai/stable-diffusion-3-medium/resolve/main/sd3_medium_incl_clips.safetensors?download=true",
        force_build=True,
    )
)

app = modal.App(name="comfyui")


@app.cls(
    allow_concurrent_inputs=100,
    gpu="any",
    image=comfyui_image,
    timeout=1800,
    container_idle_timeout=300,
)
class ComfyUI:
    def _run_comfyui_server(self, port=8188):
        cmd = f"cd /root/ComfyUI && python main.py --dont-print-server --listen --port {port}"
        subprocess.Popen(cmd, shell=True)

    @modal.enter()
    def prepare_comfyui(self):
        # runs on a different port as to not conflict with the UI instance
        self._run_comfyui_server(port=8189)

    @modal.web_server(8188, startup_timeout=30)
    def ui(self):
        self._run_comfyui_server()
