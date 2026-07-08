# Docker Compose startup script for Windows PowerShell
Write-Host "Starting multi-container Docker services..." -ForegroundColor Green
docker-compose up --build -d
