#!/usr/bin/env bash
set -euo pipefail

# Installs Meta FAIR TRIBE v2 from upstream repo into isolated Python 3.11+ venv
VENV_DIR="${1:-.venv-tribev2}"

if command -v uv >/dev/null 2>&1; then
  uv venv --python 3.11 "$VENV_DIR"
  uv pip install --python "$VENV_DIR/bin/python" "tribev2[plotting] @ git+https://github.com/facebookresearch/tribev2.git"
else
  python3.11 -m venv "$VENV_DIR"
  "$VENV_DIR/bin/pip" install --upgrade pip
  "$VENV_DIR/bin/pip" install "tribev2[plotting] @ git+https://github.com/facebookresearch/tribev2.git"
fi

echo "Installed TRIBE v2 in $VENV_DIR. Export HF_TOKEN (with meta-llama/Llama-3.2-3B access) before running scripts/tribev2_precheck.py."
