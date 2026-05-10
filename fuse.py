import subprocess

def fuse_model():
    print("🔗 Fusing Adapter into Base Model...")
    command = [
        "python", "-m", "mlx_lm.fuse",
        "--model", "mlx-community/Phi-3-mini-4k-instruct-4bit",
        "--adapter-path", "adapters",  # <--- CRITICAL: Points to your training results
        "--save-path", "Aether-Logistics-Final"
    ]
    
    try:
        subprocess.run(command, check=True)
        print("✅ Model fused and saved to 'Aether-Logistics-Final' folder.")
    except subprocess.CalledProcessError as e:
        print(f"❌ Fusion failed: {e}")

if __name__ == "__main__":
    fuse_model()