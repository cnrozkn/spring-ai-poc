# 📚 Kullanım Rehberi

Fashion AI'nın tüm özelliklerini nasıl kullanacağınızı açıklar.

---

## 🎯 3 Farklı AI Yaklaşımı

### 1️⃣ Modelfile ile Özelleştirme ⚡

**Durum:** ✅ Aktif (otomatik oluşturulur)

**Manuel oluşturma:**
```bash
./scripts/setup/create-custom-model.ps1  # Windows
./scripts/setup/create-custom-model.sh   # Linux/Mac
```

**Avantajlar:** Hızlı (5-10 dk), Ek veri gerektirmez  
**Dezavantajlar:** Model öğrenmez, Yeni bilgi eklenemez

---

### 2️⃣ RAG - Fashion Knowledge Base 📚

**Durum:** ✅ Aktif (her istekte kullanılır)

**Özelleştirme:**
```bash
# Bilgi bankasını düzenle
notepad src/main/resources/fashion-knowledge-base.json

# Uygulamayı yeniden başlat
docker-compose restart fashion-api
```

**İçerik:**
- 8 renk kombinasyonu kuralı
- 5 stil ve kesim rehberi
- 4 sezon önerisi
- 5 ortam rehberi
- Sık yapılan hatalar ve ipuçları

**Avantajlar:** Özel bilgi eklenebilir, Gerçek zamanlı güncelleme  
**Dezavantajlar:** Prompt büyür, Biraz yavaş

---

### 3️⃣ Fine-Tuning 🎓

**Durum:** 📚 Rehber hazır (manuel eğitim)

**Detaylı rehber:** [FINE_TUNING_GUIDE.md](FINE_TUNING_GUIDE.md)

**Avantajlar:** En iyi performans, Domain-specific  
**Dezavantajlar:** Karmaşık (3-7 gün), GPU gerekir

---

## 📡 API Kullanımı

### Endpoint: `POST /api/outfit/recommend`

**Request:**
```
Content-Type: multipart/form-data
images: MultipartFile[] (max 10 adet)
```

**Response:**
```json
{
  "success": true,
  "recommendation": "Detaylı kombin önerisi...",
  "selectedItems": ["Resim 1", "Resim 3"],
  "reasoning": "Renk uyumu mükemmel...",
  "error": null
}
```

---

### cURL Örneği

```bash
curl -X POST http://localhost:8080/api/outfit/recommend \
  -F "images=@pantolon1.jpg" \
  -F "images=@pantolon2.jpg" \
  -F "images=@gomlek1.jpg" \
  -F "images=@gomlek2.jpg"
```

---

### PowerShell (Windows)

```powershell
$files = @{
    images = @(
        Get-Item "C:\path\to\pantolon1.jpg"
        Get-Item "C:\path\to\gomlek1.jpg"
    )
}

Invoke-RestMethod -Uri "http://localhost:8080/api/outfit/recommend" -Method Post -Form $files
```

---

### Python

```python
import requests

url = "http://localhost:8080/api/outfit/recommend"
files = [
    ('images', open('pantolon1.jpg', 'rb')),
    ('images', open('gomlek1.jpg', 'rb'))
]

response = requests.post(url, files=files)
print(response.json())
```

---

### JavaScript/Node.js

```javascript
const FormData = require('form-data');
const fs = require('fs');
const axios = require('axios');

const form = new FormData();
form.append('images', fs.createReadStream('pantolon1.jpg'));
form.append('images', fs.createReadStream('gomlek1.jpg'));

axios.post('http://localhost:8080/api/outfit/recommend', form, {
  headers: form.getHeaders()
})
.then(response => console.log(response.data));
```

---

## 🔧 Yapılandırma

### Model Seçimi

```properties
# src/main/resources/application.properties
ollama.model=fashion-expert    # Özel model (varsayılan)
# ollama.model=llava           # Base model
```

### Model Parametreleri

```dockerfile
# Modelfile içinde
PARAMETER temperature 0.7      # Yaratıcılık (0-1)
PARAMETER top_p 0.9           # Çeşitlilik
PARAMETER top_k 40            # Token havuzu
PARAMETER num_ctx 4096        # Context boyutu
```

---

## 📊 Performance İyileştirme

### GPU Kullanımı

`docker-compose.yml` içinde GPU desteği:
```yaml
deploy:
  resources:
    reservations:
      devices:
        - driver: nvidia
          count: all
```

### Model Boyutu

```bash
# 7B model (hızlı, hafif)
ollama pull llava:7b

# 13B model (daha iyi ama yavaş)
ollama pull llava:13b
```

### Quantization

```dockerfile
FROM llava:7b-q4_0  # 4-bit (hızlı)
FROM llava:7b-q8_0  # 8-bit (dengeli)
FROM llava:7b       # Full precision
```

---

## 🐛 Sorun Giderme

### Model Çok Yavaş

```bash
# GPU kontrolü
docker exec fashion-ai-ollama nvidia-smi

# CPU thread artır
# docker-compose.yml: environment: OLLAMA_NUM_PARALLEL=4
```

### Out of Memory

```bash
# Küçük model kullan
ollama pull llama:7b-q4_0
```

### Fashion-Expert Model Bulunamadı

```bash
# Model oluştur
./scripts/setup/create-custom-model.ps1
```

### API Başlamıyor

```bash
# Log kontrolü
docker logs fashion-api-service -f

# Servisleri yeniden başlat
docker-compose restart
```

---

## 🎓 Best Practices

### Görsel Kalitesi

- ✅ Net, iyi aydınlatılmış
- ✅ Düz arka plan (beyaz/gri)
- ✅ Merkezi, tam görünür
- ❌ Bulanık veya karanlık

### Prompt Yazma

- ✅ Açık ve spesifik sorular
- ✅ "Bu kombin için önerin?"
- ❌ Belirsiz: "Ne düşünüyorsun?"

### Model Seçimi

| Senaryo | Önerilen Model | Neden |
|---------|---------------|-------|
| Hızlı test | `llava:7b-q4_0` | Hızlı, hafif |
| Production | `fashion-expert` | Özelleştirilmiş |
| En iyi | Fine-tuned | Domain-specific |

---

## 📞 Destek

- GitHub Issues - Bug raporları
- GitHub Discussions - Sorular
- [README.md](../README.md) - Genel bakış
- [INDEX.md](INDEX.md) - Dokümantasyon haritası

---

**Detaylı bilgi için:** [FINE_TUNING_GUIDE.md](FINE_TUNING_GUIDE.md) | [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)
