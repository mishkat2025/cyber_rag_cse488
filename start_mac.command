#!/bin/bash
# CyberRAG: start the app on a Mac. Double-click this file in Finder (run setup_mac.command once before).
# The page opens at http://127.0.0.1:8000. Close this window, or press Ctrl+C, to stop the app.

cd "$(dirname "$0")"
if [ ! -x .venv/bin/python ]; then
  echo "Run setup_mac.command first."
  read -n 1 -s -r -p "Press any key to close."; echo; exit 1
fi
bash run.sh "$@"
status=$?
if [ $status -ne 0 ]; then
  read -n 1 -s -r -p "The app stopped (see above). Press any key to close."; echo
fi
exit $status
