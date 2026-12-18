#!/usr/bin/env bash
set -e
python3 -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
echo "Готово. Активируйте окружение: source .venv/bin/activate"
