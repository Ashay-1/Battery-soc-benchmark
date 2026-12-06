#!/usr/bin/env bash
# One-time setup for Mac/Linux. Run from this folder:  bash setup_mac_linux.sh
set -e
cd "$(dirname "$0")"
ENV=battery

if ! command -v conda >/dev/null 2>&1; then
  for d in "$HOME/miniconda3" "$HOME/anaconda3" "$HOME/opt/anaconda3" "$HOME/opt/miniconda3" \
           "/opt/anaconda3" "/opt/miniconda3" "/opt/homebrew/anaconda3" "/opt/homebrew/Caskroom/miniconda/base"; do
    if [ -x "$d/bin/conda" ]; then export PATH="$d/bin:$PATH"; break; fi
  done
fi
if ! command -v conda >/dev/null 2>&1; then
  if false; then :
  else
    echo ">> Installing Miniconda into ~/miniconda3"
    OS=$(uname -s); ARCH=$(uname -m)
    [ "$OS" = "Darwin" ] && OS=MacOSX
    curl -L -o /tmp/miniconda.sh "https://repo.anaconda.com/miniconda/Miniconda3-latest-${OS}-${ARCH}.sh"
    bash /tmp/miniconda.sh -b -p "$HOME/miniconda3"
    export PATH="$HOME/miniconda3/bin:$PATH"
    conda init "$(basename "$SHELL")" >/dev/null
  fi
fi

echo ">> Creating conda environment '$ENV' (Python 3.12, conda-forge)"
conda create -y -n $ENV -c conda-forge --override-channels python=3.12
conda run -n $ENV python -m pip install --upgrade pip
conda run -n $ENV python -m pip install -r requirements.txt

echo ">> Checking install"
conda run -n $ENV python -c "import pybamm; print('PyBaMM', pybamm.__version__, 'OK')"

if command -v git >/dev/null 2>&1 && [ ! -d .git ]; then
  git init -q && git add . && git commit -qm "Project skeleton" && echo ">> Git repo initialised"
fi

echo ">> Running first script (takes ~1 min)"
conda run -n $ENV python scripts/01_compare_models.py && { command -v open >/dev/null && open results/figures/01_model_comparison.png || true; }

echo ""
echo "Done. Next time, open a NEW terminal, then:"
echo "  conda activate $ENV"
echo "  python scripts/01_compare_models.py"
