# TRIBE v2 Setup (`facebookresearch/tribev2.git`)

Install [Meta FAIR TRIBE v2](https://github.com/facebookresearch/tribev2.git) cleanly into a dedicated Python `3.11+` environment (requires ~`15–18 GB` disk space + `HF_TOKEN` with `meta-llama/Llama-3.2-3B` license accepted):

```bash
bash tools/tribev2/setup_tribev2.sh
export HF_TOKEN="hf_..."
.venv-tribev2/bin/python scripts/tribev2_precheck.py --text path/to/script.txt
.venv-tribev2/bin/python scripts/tribev2_precheck.py --video output/reel.mp4
```
