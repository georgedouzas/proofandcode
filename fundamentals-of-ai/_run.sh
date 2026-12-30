#!/bin/sh
# Runner of the code blocks of Fundamentals of AI (openspec fundamentals-of-ai-tutorial, D4 and D5): the .venv-ai
# Python, offline, with the models of models.lock from HF_HOME and a fixed thread count, so outputs repeat.
HERE="$(cd "$(dirname "$0")" && pwd)"
export HF_HOME="${HF_HOME:-$HOME/.cache/proofandcode-hf}"
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 HF_DATASETS_OFFLINE=1
export TOKENIZERS_PARALLELISM=false
export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4
exec "$HERE/../.venv-ai/bin/python" "$@"
