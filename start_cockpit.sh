#!/bin/bash
DIR="$(cd "$(dirname "$0")" && pwd)"
export PATH="/home/amit/.local/bin:$DIR/venv/bin:$PATH"
export RUNNER_HOST=0.0.0.0
export RUNNER_PORT=5050
export PORT=5050
cd "$DIR/Unified_Cockpit"
echo "Starting ElectreeFi Unified Test Cockpit on http://0.0.0.0:5050..."
exec "$DIR/venv/bin/python" unified_server.py
