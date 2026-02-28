#!/usr/bin/env bash
set -euo pipefail

# Start the Flask app on PORT (default 5001) and open the URL in the default browser (macOS `open`).
PORT="${PORT:-5001}"
HOST="${HOST:-127.0.0.1}"

cd "$(dirname "$0")"

# Kill existing process on the port if any
pids=$(lsof -t -i:"${PORT}" || true)
if [ -n "$pids" ]; then
  echo "Killing existing PIDs on port ${PORT}: $pids"
  kill $pids || true
  sleep 0.3
fi

export FLASK_APP=app.py
export FLASK_DEBUG=0

echo "Starting app on ${HOST}:${PORT} (FLASK_DEBUG=${FLASK_DEBUG})"
nohup env FLASK_DEBUG=${FLASK_DEBUG} PORT=${PORT} python3 app.py > run_browser.log 2>&1 &
APP_PID=$!
echo "App PID: ${APP_PID}"

sleep 0.8
echo "Opening http://${HOST}:${PORT} in the default browser..."
open "http://${HOST}:${PORT}"

echo "--- Log (last 200 lines) ---"
tail -n 200 run_browser.log || true

echo "To stop the server: kill ${APP_PID} or lsof -t -i:${PORT} | xargs kill"
