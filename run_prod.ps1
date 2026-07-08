# Production startup script for Windows PowerShell
Write-Host "Starting production application server..." -ForegroundColor Green
$env:APP_ENV="production"
$env:PYTHONPATH=$PSScriptRoot
uvicorn ai.app:app --host 0.0.0.0 --port 8000 --workers 4 --log-level info
