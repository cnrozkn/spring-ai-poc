#!/bin/bash

echo "🎨 Fashion Expert AI Model Oluşturuluyor..."
echo ""

# Renk kodları
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Ollama kurulu mu kontrol et
if ! command -v docker &> /dev/null; then
    echo -e "${RED}❌ Docker kurulu değil!${NC}"
    exit 1
fi

# Docker container çalışıyor mu kontrol et
if ! docker ps | grep -q "fashion-ai-ollama"; then
    echo -e "${YELLOW}⚠️  Ollama container çalışmıyor. Başlatılıyor...${NC}"
    docker-compose up -d ollama
    echo "⏳ Ollama servisinin başlaması bekleniyor (30 saniye)..."
    sleep 30
fi

echo -e "${BLUE}📥 LLaVA base model kontrol ediliyor...${NC}"
docker exec fashion-ai-ollama ollama list

# LLaVA yoksa indir
if ! docker exec fashion-ai-ollama ollama list | grep -q "llava"; then
    echo -e "${YELLOW}📥 LLaVA model indiriliyor (bu işlem 5-15 dakika sürebilir)...${NC}"
    docker exec fashion-ai-ollama ollama pull llava
fi

echo ""
echo -e "${BLUE}🔧 Fashion Expert modeli oluşturuluyor...${NC}"

# Modelfile'ı container'a kopyala
docker cp Modelfile fashion-ai-ollama:/tmp/Modelfile

# Özel modeli oluştur
docker exec fashion-ai-ollama ollama create fashion-expert -f /tmp/Modelfile

echo ""
echo -e "${GREEN}✅ Fashion Expert modeli başarıyla oluşturuldu!${NC}"
echo ""
echo -e "${BLUE}📋 Mevcut modeller:${NC}"
docker exec fashion-ai-ollama ollama list

echo ""
echo -e "${GREEN}🎉 Artık 'fashion-expert' modelini kullanabilirsiniz!${NC}"
echo ""
echo -e "${YELLOW}📝 Kullanım:${NC}"
echo "   application.properties dosyasında:"
echo "   ollama.model=fashion-expert"
echo ""
echo -e "${BLUE}🧪 Test etmek için:${NC}"
echo "   docker exec -it fashion-ai-ollama ollama run fashion-expert"
echo ""

