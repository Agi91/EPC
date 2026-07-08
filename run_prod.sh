#!/bin/bash
# Production startup script for Linux
echo "Starting production application server..."
export APP_ENV=production
export PYTHONPATH=$(pwd)
uvicorn ai.app:app --host 0.0.0.0 --port 8000 --workers 4 --log-level info
