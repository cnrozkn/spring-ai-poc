# Ollama Model Setup Script for Windows
# This script pulls the LLaVA model into the Ollama container

Write-Host "==================================" -ForegroundColor Cyan
Write-Host "Fashion Outfit AI - Model Setup" -ForegroundColor Cyan
Write-Host "==================================" -ForegroundColor Cyan
Write-Host ""

# Check if docker is running
try {
    docker info | Out-Null
    Write-Host "✅ Docker is running" -ForegroundColor Green
} catch {
    Write-Host "❌ Docker is not running. Please start Docker Desktop and try again." -ForegroundColor Red
    exit 1
}

# Check if ollama container is running
$containerCheck = docker ps | Select-String "fashion-ai-ollama"
if (-not $containerCheck) {
    Write-Host "❌ Ollama container is not running." -ForegroundColor Red
    Write-Host "Please start the services first with: docker-compose up -d" -ForegroundColor Yellow
    exit 1
}

Write-Host "✅ Ollama container found" -ForegroundColor Green
Write-Host ""

Write-Host "📥 Pulling LLaVA model (this may take 5-15 minutes)..." -ForegroundColor Yellow
Write-Host ""

docker exec -it fashion-ai-ollama ollama pull llava

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "==================================" -ForegroundColor Green
    Write-Host "✅ Setup completed successfully!" -ForegroundColor Green
    Write-Host "==================================" -ForegroundColor Green
    Write-Host ""
    Write-Host "You can now use the API:" -ForegroundColor Cyan
    Write-Host "http://localhost:8080/api/outfit/recommend" -ForegroundColor White
    Write-Host ""
    Write-Host "Check if the API is healthy:" -ForegroundColor Cyan
    Write-Host "curl http://localhost:8080/api/outfit/health" -ForegroundColor White
} else {
    Write-Host ""
    Write-Host "❌ Failed to pull the model. Please check the logs:" -ForegroundColor Red
    Write-Host "docker logs fashion-ai-ollama" -ForegroundColor Yellow
    exit 1
}

