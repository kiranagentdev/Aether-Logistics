import subprocess

def run_training():
    print("🚀 Starting Aether-Logistics Fine-Tuning...")
    # Updated to use the 'lora' subcommand syntax
    command = [
        "python", "-m", "mlx_lm", "lora",
        "--model", "mlx-community/Phi-3-mini-4k-instruct-4bit",
        "--train",
        "--data", "data",
        "--iters", "200",
        "--batch-size", "1",
        "--learning-rate", "1e-5"
    ]
    subprocess.run(command)

if __name__ == "__main__":
    run_training()