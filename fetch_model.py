# /// script
# dependencies = [
#   "huggingface_hub[hf_transfer]",
# ]
# ///

import os
from pathlib import Path
from huggingface_hub import snapshot_download

# Enable fast Rust-based transfers
os.environ["HF_HUB_ENABLE_HF_TRANSFER"] = "1"

def download_to_local():
    repo_id = "mlx-community/DeepSeek-R1-Distill-Llama-8B-8bit"
    # Define the local path
    local_folder = Path("models/DeepSeek-R1-MLX-8bit")
    
    print(f"Downloading {repo_id} to ./{local_folder}...")
    
    # Create the directory if it doesn't exist
    local_folder.mkdir(parents=True, exist_ok=True)

    path = snapshot_download(
        repo_id=repo_id,
        local_dir=local_folder,
        # local_dir_use_symlinks=False is often better for portability
        local_dir_use_symlinks=False, 
        resume_download=True
    )
    
    print(f"\nSuccess! Model files are located in: {path}")

if __name__ == "__main__":
    download_to_local()