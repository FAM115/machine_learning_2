import os
import subprocess

import modal

fooocus_port = 7865
server_timeout = 1200
modal_gpu = "any"
FORCE_BUILD = True

app = modal.App(
    "fooocus",
    image=modal.Image.debian_slim(python_version="3.11")
    .apt_install("wget", "git", "libgl1", "libglib2.0-0", force_build=FORCE_BUILD)
    .run_commands(
        [
            "cd /root && git clone https://github.com/lllyasviel/Fooocus.git",
            "cd /root/Fooocus && pip install -r requirements_versions.txt",
        ],
        force_build=FORCE_BUILD,
    ),
)

# volume = modal.Volume.from_name("fooocus", create_if_missing=True)


@app.function(
    cpu=2,
    gpu=modal_gpu,
    memory=128,
    # keep_warm=1,
    concurrency_limit=1,
    # volumes={"/root/Fooocus/models": volume},
    _allow_background_volume_commits=True,
    allow_concurrent_inputs=100,
    timeout=server_timeout,
    container_idle_timeout=300,
)
@modal.web_server(port=fooocus_port, startup_timeout=server_timeout)
def run_fooocus():
    fooocus_process = f"""cd /root/Fooocus && python entry_with_update.py --listen --port {fooocus_port}"""
    subprocess.Popen(fooocus_process, shell=True)
