#!/usr/bin/env bash
set -euo pipefail

shopt -s nullglob
wheels=(dist/dcc-*.whl)
if (( ${#wheels[@]} != 1 )); then
    echo "Expected one built DCC wheel in dist/. Run python scripts/validate.py --wheel first." >&2
    exit 1
fi
poetry run python -m pip install --force-reinstall --no-deps "${wheels[0]}"
poetry run python -c "from dcc.dcc_core import Point; print(Point(0.0, 0.0).GetCoordinates())"
