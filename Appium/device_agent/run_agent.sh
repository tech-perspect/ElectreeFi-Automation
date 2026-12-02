#!/usr/bin/env bash
# ElectreeFi Device Agent launcher (Linux server node).
# Recommended: run via the systemd user units in DEVICE_LAB_SETUP.md instead of by hand.
set -euo pipefail
cd "$(dirname "$0")/.."
if [ ! -f device_agent/.env ]; then
  echo "[ERROR] Appium/device_agent/.env missing. cp device_agent/.env.example device_agent/.env and set AGENT_TOKEN" >&2
  exit 1
fi
PY="../venv/bin/python3"
[ -x "$PY" ] || PY="venv/bin/python3"
[ -x "$PY" ] || PY="python3"
if ! curl -fs http://127.0.0.1:4723/status >/dev/null 2>&1; then
  echo "Starting Appium on 127.0.0.1:4723 ..."
  nohup appium --address 127.0.0.1 --port 4723 --relaxed-security > "$HOME/appium.log" 2>&1 < /dev/null &
  sleep 5
fi
exec "$PY" device_agent/agent.py
