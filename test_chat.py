import subprocess

def start_chat():
    print("💬 Opening Aether-Logistics Chat...")
    command = [
        "python", "-m", "mlx_lm.chat",
        "--model", "mlx-community/Phi-3-mini-4k-instruct-4bit",
        "--adapter-path", "adapters"
    ]
    subprocess.run(command)

if __name__ == "__main__":
    start_chat()