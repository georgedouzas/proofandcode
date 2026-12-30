#!/usr/bin/env python3
"""Download the models of models.lock at their pinned revisions into HF_HOME (design D5).

Usage (online, once): .venv-ai/bin/python fundamentals-of-ai/prefetch_models.py [--check]

Each model is fetched at the commit hash recorded in models.lock: its configuration, tokenizer and processor files,
and its PyTorch weights as safetensors where the repository has them (otherwise its pytorch_model.bin). Flax,
TensorFlow, ONNX and other weight formats are skipped. The cache's `main` reference of each model is set to its
pinned commit, so that loading it by repo id offline gives that revision. With --check nothing is downloaded: each model is loaded
offline from the cache, and the time it takes and the total cache size are reported.
"""
import os
import sys
import time
from pathlib import Path

os.environ.setdefault("HF_HOME", str(Path.home() / ".cache" / "proofandcode-hf"))
LOCK = Path(__file__).with_name("models.lock")
CONFIG = ["*.json", "*.txt", "*.model", "*.jinja", "*.py"]


def models():
    for line in LOCK.read_text().splitlines():
        if line.strip() and not line.startswith("#"):
            repo, revision, licence, size = (part.strip() for part in line.split("|"))
            yield repo, revision


def fetch(repo, revision):
    from huggingface_hub import HfApi, snapshot_download
    files = {s.rfilename for s in HfApi().model_info(repo, revision=revision).siblings}
    weights = ["*.safetensors"] if any(f.endswith(".safetensors") for f in files) else ["pytorch_model.bin"]
    path = snapshot_download(repo, revision=revision, allow_patterns=CONFIG + weights)
    pin(repo, revision)
    return path


def pin(repo, revision):
    """Point the cache's `main` reference at the pinned commit, so that loading by repo id offline (without a revision,
    as scikit-ai's HFBackend does) resolves to the revision of models.lock."""
    ref = Path(os.environ["HF_HOME"]) / "hub" / ("models--" + repo.replace("/", "--")) / "refs" / "main"
    ref.parent.mkdir(parents=True, exist_ok=True)
    ref.write_text(revision)


def check(repo, revision):
    """Load the model offline at its revision; returns the seconds taken."""
    os.environ["HF_HUB_OFFLINE"] = "1"
    start = time.time()
    if repo.startswith("google/ddpm"):
        from diffusers import DDPMPipeline
        DDPMPipeline.from_pretrained(repo, revision=revision)
    else:
        from transformers import AutoConfig, AutoModel
        AutoModel.from_pretrained(repo, revision=revision, config=AutoConfig.from_pretrained(repo, revision=revision))
    return time.time() - start


def main(argv):
    cache = Path(os.environ["HF_HOME"])
    for repo, revision in models():
        pin(repo, revision)
        if "--check" in argv:
            print(f"{repo}: loads offline in {check(repo, revision):.1f} s")
        else:
            print(f"{repo}: {fetch(repo, revision)}")
    size = sum(p.stat().st_size for p in cache.rglob("*") if p.is_file() and not p.is_symlink())  # snapshots link to blobs
    print(f"cache {cache}: {size / 1e9:.2f} GB")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
