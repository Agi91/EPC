#!/bin/bash
# Local development startup script for Linux
echo "Starting local development server..."
export APP_ENV=development
export PYTHONPATH=$(pwd)
python ai/app.py
