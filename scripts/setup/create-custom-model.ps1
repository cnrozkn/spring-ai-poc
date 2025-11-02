# Fashion Expert AI Model Oluşturma Script'i (Windows PowerShell)

Write-Host "🎨 Fashion Expert AI Model Oluşturuluyor..." -ForegroundColor Cyan
Write-Host ""

# Docker kurulu mu kontrol et
$dockerInstalled = Get-Command docker -ErrorAction SilentlyContinue
if (-not $dockerInstalled) {
    Write-Host "❌ Docker kurulu değil!" -ForegroundColor Red
    exit 1
}

# Docker container çalışıyor mu kontrol et
$ollamaRunning = docker ps | Select-String "fashion-ai-ollama"
if (-not $ollamaRunning) {
    Write-Host "⚠️  Ollama container çalışmıyor. Başlatılıyor..." -ForegroundColor Yellow
    docker-compose up -d ollama
    Write-Host "⏳ Ollama servisinin başlaması bekleniyor (30 saniye)..." -ForegroundColor Yellow
    Start-Sleep -Seconds 30
}

Write-Host "📥 LLaVA base model kontrol ediliyor..." -ForegroundColor Blue
docker exec fashion-ai-ollama ollama list

# LLaVA yoksa indir
$llavaExists = docker exec fashion-ai-ollama ollama list | Select-String "llava"
if (-not $llavaExists) {
    Write-Host "📥 LLaVA model indiriliyor (bu işlem 5-15 dakika sürebilir)..." -ForegroundColor Yellow
    docker exec fashion-ai-ollama ollama pull llava
}

Write-Host ""
Write-Host "🔧 Fashion Expert modeli oluşturuluyor..." -ForegroundColor Blue

# Modelfile'ı container'a kopyala
docker cp Modelfile fashion-ai-ollama:/tmp/Modelfile

# Özel modeli oluştur
docker exec fashion-ai-ollama ollama create fashion-expert -f /tmp/Modelfile

Write-Host ""
Write-Host "✅ Fashion Expert modeli başarıyla oluşturuldu!" -ForegroundColor Green
Write-Host ""
Write-Host "📋 Mevcut modeller:" -ForegroundColor Blue
docker exec fashion-ai-ollama ollama list

Write-Host ""
Write-Host "🎉 Artık 'fashion-expert' modelini kullanabilirsiniz!" -ForegroundColor Green
Write-Host ""
Write-Host "📝 Kullanım:" -ForegroundColor Yellow
Write-Host "   application.properties dosyasında:"
Write-Host "   ollama.model=fashion-expert"
Write-Host ""
Write-Host "🧪 Test etmek için:" -ForegroundColor Blue
Write-Host "   docker exec -it fashion-ai-ollama ollama run fashion-expert"
Write-Host ""

