#!/usr/bin/env bash
# Starts CyberRAG on a Mac (or Linux):  bash run.sh
#   --build       build the web page again first (after changing frontend/src)
#   --port 8001   use another port
#   --no-browser  do not open the page
set -euo pipefail
cd "$(dirname "$0")"

build=false; port=8000; browser=true
while [ $# -gt 0 ]; do
  case "$1" in
    --build) build=true ;;
    --port) port="${2:?--port needs a number}"; shift ;;
    --no-browser) browser=false ;;
    *) echo "Unknown option: $1"; exit 1 ;;
  esac
  shift
done

python=.venv/bin/python
if [ ! -x "$python" ]; then
  echo "The Python environment (.venv) is missing. Follow 'First time' in README.md."; exit 1
fi
if "$python" -c "import socket,sys; s=socket.socket(); s.settimeout(1); sys.exit(s.connect_ex(('127.0.0.1', $port)))"; then
  echo "Port $port is already in use. Is CyberRAG already running? Otherwise use: bash run.sh --port 8001"; exit 1
fi
if $build || [ ! -f frontend/dist/index.html ]; then
  command -v npm >/dev/null || { echo "The web page must be built first, which needs Node.js: https://nodejs.org"; exit 1; }
  [ -d frontend/node_modules ] || npm --prefix frontend ci
  npm --prefix frontend run build
fi

url="http://127.0.0.1:$port"
if $browser; then
  # Waits in the background until the app answers, then opens the page
  ( for _ in $(seq 120); do
      if curl -fs -o /dev/null --max-time 10 "$url/health"; then open "$url" 2>/dev/null || xdg-open "$url"; break; fi
      sleep 1
    done ) >/dev/null 2>&1 &
fi
echo "Starting CyberRAG at $url (about 30 seconds). Press Ctrl+C to stop."
exec "$python" -m uvicorn backend.main:app --host 127.0.0.1 --port "$port"
