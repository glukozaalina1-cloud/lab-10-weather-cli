#!/usr/bin/env bash
set -euo pipefail

python main.py --help
python main.py -i data/input.txt -m stats
python main.py -i data/input.txt -m process --reference 1000 -v
