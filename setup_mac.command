#!/bin/bash
# CyberRAG: one-time setup on a Mac. Double-click this file in Finder,
# or run it in Terminal:  bash setup_mac.command
#
# It installs uv (a small tool that installs Python, no admin password needed), makes the
# Python 3.11 environment .venv, installs all packages (about 1 GB), unpacks cyberrag_mac_files.zip
# (from this folder or from Downloads) and checks the data files.
# Running it again is safe: finished steps are skipped.

cd "$(dirname "$0")"
step() { printf '\n\033[1m==> %s\033[0m\n' "$1"; }
stop() {
  printf '\n\033[31mStopped: %s\033[0m\n' "$1"
  read -n 1 -s -r -p "Press any key to close."; echo; exit 1
}

[ "$(uname -s)" = "Darwin" ] || stop "this file is for macOS."
macos=$(sw_vers -productVersion)
[ "${macos%%.*}" -ge 15 ] || stop "macOS 15 or newer is needed (for faiss-cpu 1.16.1). This Mac has $macos."

step "1/4  uv (installs Python for you)"
export PATH="$HOME/.local/bin:$PATH"
if ! command -v uv >/dev/null; then
  curl -LsSf https://astral.sh/uv/install.sh | sh || stop "could not install uv. Check the internet connection."
fi
uv --version

step "2/4  Python 3.11 environment (.venv)"
if [ ! -x .venv/bin/python ]; then
  uv venv --python 3.11 .venv || stop "could not make the Python 3.11 environment."
fi
.venv/bin/python --version

step "3/4  Packages (about 1 GB the first time, then quick)"
uv pip install --python .venv/bin/python torch==2.14.1 || stop "could not install PyTorch."
uv pip install --python .venv/bin/python -r backend/requirements.txt || stop "could not install the packages."

step "4/4  Data files and models (the same checks the app makes when it starts)"
# The data bundle: the zip, or the folder Safari makes when it unpacks the zip by itself
for zip in "cyberrag_mac_files.zip" "$HOME/Downloads/cyberrag_mac_files.zip"; do
  if [ -f "$zip" ]; then
    echo "Unpacking $zip (files already here are kept) ..."
    unzip -q -n "$zip" -d . || stop "could not unpack $zip."
    break
  fi
done
for dir in "cyberrag_mac_files" "$HOME/Downloads/cyberrag_mac_files"; do
  if [ -d "$dir/data" ]; then
    echo "Copying the files from $dir (files already here are kept) ..."
    cp -Rn "$dir"/. . || stop "could not copy the files from $dir."
    break
  fi
done
.venv/bin/python - <<'PY'
import sys
import torch
from backend import config as cfg
from backend.rag import ArtifactError, Store, local_model

try:
    store = Store(cfg.Files.for_set(cfg.EMBED_SET))
    local_model(store.model_name)
    local_model(cfg.RERANK_MODEL)
except ArtifactError as e:
    print(f"Problem: {e}")
    sys.exit(3)
gpu = "Apple GPU (MPS)" if torch.backends.mps.is_available() else "CPU only"
print(f"OK: {store.n_children:,} passages of set {store.tag}, all indexes and both models found. Device: {gpu}.")
PY
check=$?
if [ $check -eq 3 ]; then
  stop "the data files are missing or do not match (see the Problem line above). Put cyberrag_mac_files.zip, or the folder Safari unpacked it into, into this folder or into Downloads, then run this file again."
elif [ $check -ne 0 ]; then
  stop "the Python check failed (see the error above). If it mentions OMP, run: KMP_DUPLICATE_LIB_OK=TRUE bash setup_mac.command. Otherwise delete the .venv folder and run this file again."
fi
[ -f frontend/dist/index.html ] || stop "the web page (frontend/dist) is missing. It is in cyberrag_mac_files.zip."

printf '\n\033[32mSetup finished.\033[0m\n'
echo "Next: install LM Studio (https://lmstudio.ai), download google/gemma-4-e4b and qwen3.5-4b,"
echo "start its server (Developer tab, Start Server), then double-click start_mac.command."
if [ ! -d "/Applications/LM Studio.app" ]; then
  echo "(LM Studio is not installed yet.)"
fi
read -n 1 -s -r -p "Press any key to close."; echo
