import subprocess

import modal

swarmui_image = (
    modal.Image.debian_slim(python_version="3.11")
    .apt_install("git", "wget")
    .run_commands(
        "cd /root && wget https://github.com/mcmonkeyprojects/SwarmUI/releases/download/0.6.5-Beta/install-linux.sh -O install-linux.sh",
        "cd /root && chmod +x install-linux.sh",
        force_build=True,
    )
)

app = modal.App(name="swarmui")


@app.cls(
    gpu="any",
    image=swarmui_image,
    timeout=1800,
    allow_concurrent_inputs=100,
    container_idle_timeout=300,
)
class SwarmUI:
    @modal.web_server(7801, startup_timeout=60 * 10)
    def ui(self):
        cmd = "cd /root && ./install-linux.sh --host 0.0.0.0"
        subprocess.Popen(cmd, shell=True)
