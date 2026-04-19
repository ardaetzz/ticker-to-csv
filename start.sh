#!/bin/bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# Check Python 3
if ! command -v python3 &>/dev/null; then
    echo "Python 3 is not installed. Get it at https://www.python.org/downloads/"
    exit 1
fi

PY_VERSION=$(python3 -c "import sys; print(sys.version_info.minor)")
if [ "$PY_VERSION" -lt 9 ]; then
    echo "Python 3.9 or higher is required."
    exit 1
fi

# Create venv if missing
if [ ! -d ".venv" ]; then
    echo "Setting up virtual environment..."
    python3 -m venv .venv
fi

source .venv/bin/activate

# Install dependencies if needed
if ! python -c "import yfinance" &>/dev/null 2>&1; then
    echo "Installing dependencies..."
    pip install -r requirements.txt --quiet
fi

# Warn if tkinter is missing (common with Homebrew Python)
if ! python -c "import tkinter" &>/dev/null 2>&1; then
    PY_MAJOR_MINOR=$(python3 -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
    echo ""
    echo "Warning: Tkinter is not available — GUI mode will not work."
    echo "To fix it, run: brew install python-tk@${PY_MAJOR_MINOR}"
    echo "Then re-run this script. Falling back to console mode."
    echo ""
    exec python main.py --console
fi

python main.py "$@"
