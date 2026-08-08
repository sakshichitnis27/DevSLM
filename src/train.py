"""Version-aware wrapper around MLX-LM's LoRA CLI; does not invent metrics."""
import argparse, subprocess, sys
from pathlib import Path

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="configs/lora.yaml")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    cmd = [sys.executable, "-m", "mlx_lm", "lora", "--config", args.config]
    print("Command:", " ".join(cmd))
    if args.dry_run: return
    print("Run `python -m mlx_lm lora --help` first if this installed version rejects the config.")
    subprocess.run(cmd, check=True)

if __name__ == "__main__": main()

