#!/usr/bin/env bash
# Start the Flask app with optional PORT and HOST (defaults shown)
set -euo pipefail

# Defaults
PORT="${PORT:-5001}"
HOST="${HOST:-127.0.0.1}"

export FLASK_APP=app.py
# Keep FLASK_DEBUG unset to let app.py default to debug True, or set externally
export FLASK_DEBUG="${FLASK_DEBUG:-1}"

echo "Starting app on ${HOST}:${PORT} (FLASK_DEBUG=${FLASK_DEBUG})"
python3 -m flask run --host "${HOST}" --port "${PORT}"
