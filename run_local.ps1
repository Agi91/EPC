# Local development startup script for Windows PowerShell
Write-Host "Starting local development server..." -ForegroundColor Green
$env:APP_ENV="development"
$env:PYTHONPATH=$PSScriptRoot
python ai/app.py
