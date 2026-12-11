#!/bin/sh
set -eu
python -m venv .venv
. .venv/bin/activate
pip install -e .
echo installed tool-escape-from-tarkov
# 3s5e-bb77
