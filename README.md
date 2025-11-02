# Fashion Outfit AI - Kıyafet Kombin Önerisi 👔

Yapay zeka ile akıllı kıyafet kombinasyonu önerisi sunan **tamamen lokal** Spring Boot uygulaması.

<div align="center">

![Java](https://img.shields.io/badge/Java-17-orange)
![Spring Boot](https://img.shields.io/badge/Spring%20Boot-3.2.0-green)
![Ollama](https://img.shields.io/badge/Ollama-LLaVA-blue)
![Docker](https://img.shields.io/badge/Docker-Ready-blue)

</div>

---

## ✨ Özellikler

- 🎯 **Akıllı AI Kombin Önerileri** - Çoklu görsel analizi
- 🔒 **%100 Lokal** - Verileriniz hiçbir yere gönderilmez
- 🎨 **3 Farklı AI Yaklaşımı**:
  - ⚡ Modelfile ile özelleştirme (5 dakika)
  - 📚 RAG - Fashion Knowledge Base (önerilen)
  - 🎓 Fine-Tuning desteği (ileri seviye)
- 🇹🇷 **Türkçe Dil Desteği**
- 🐳 **Tek Komutla Kurulum** - Docker Compose

---

## 🚀 Hızlı Başlangıç

### 1️⃣ Kurulum

```bash
# Projeyi klonlayın
git clone <repository-url>
cd spring-ai-poc

# Servisleri başlatın (ilk çalıştırma 10-20 dk sürebilir)
docker-compose up -d
```

### 2️⃣ Test Edin

```bash
# Health check
curl http://localhost:8080/api/outfit/health

# Kombin önerisi alın
curl -X POST http://localhost:8080/api/outfit/recommend \
  -F "images=@pantolon.jpg" \
  -F "images=@gomlek.jpg"
```

**Postman, PowerShell veya diğer yöntemler için:** [📚 Detaylı Kullanım Rehberi](docs/USAGE_GUIDE.md)

---

## 📖 Dokümantasyon

| Dosya | Açıklama | Seviye |
|-------|----------|--------|
| **[🚀 QUICKSTART](docs/QUICKSTART.md)** | Kurulum ve test | Başlangıç |
| **[📖 USAGE_GUIDE](docs/USAGE_GUIDE.md)** | Kapsamlı kullanım | Orta |
| **[🎓 FINE_TUNING_GUIDE](docs/FINE_TUNING_GUIDE.md)** | Model eğitimi | İleri |
| **[📁 PROJECT_STRUCTURE](docs/PROJECT_STRUCTURE.md)** | Proje yapısı | Orta |

---

## 🎯 3 Farklı AI Yaklaşımı

### 1. Modelfile - Hızlı Özelleştirme ⚡

**Durum:** ✅ Aktif (otomatik oluşturulur)  
**Süre:** 5-10 dakika  
**Kullanım:** Prompt ve parametre optimizasyonu

```bash
# Manuel oluşturma (opsiyonel)
./scripts/setup/create-custom-model.ps1  # Windows
./scripts/setup/create-custom-model.sh   # Linux/Mac
```

### 2. RAG - Fashion Knowledge Base 📚 (Önerilen)

**Durum:** ✅ Aktif (her istek otomatik kullanılır)  
**Süre:** Anında  
**Kullanım:** Özel moda kuralları ve renk kombinasyonları

**Özelleştirme:**

**Manuel Düzenleme:**
```bash
# Bilgi bankasını düzenle
notepad src/main/resources/fashion-knowledge-base.json

# Uygulamayı yeniden başlat
docker-compose restart fashion-api
```

**Kaggle'dan Veri Çekme (Yeni!):**
```bash
# Kaggle API kurulumu (ilk sefer)
pip install kaggle
# Kaggle'dan token alıp ~/.kaggle/kaggle.json'a yerleştirin

# Dataset indir ve dönüştür
python scripts/data/fetch_from_kaggle.py username/dataset-name
```

📚 **Detaylı Kullanım:** [scripts/data/KAGGLE_README.md](scripts/data/KAGGLE_README.md)

**İçerik:**
- 8 renk kombinasyonu kuralı
- 5 stil ve kesim rehberi
- 4 sezon önerisi
- 5 ortam rehberi
- Sık yapılan hatalar ve ipuçları

### 3. Fine-Tuning 🎓

**Durum:** 📚 Rehber hazır (manuel eğitim gerekir)  
**Süre:** 3-7 gün  
**Gereksinim:** GPU + 500+ etiketli veri

➡️ **Detaylı Rehber:** [docs/FINE_TUNING_GUIDE.md](docs/FINE_TUNING_GUIDE.md)

---

## 🛠️ Teknolojiler

- **Backend:** Spring Boot 3.2.0, Java 17
- **AI Model:** Ollama (LLaVA + Fashion-Expert)
- **RAG:** Fashion Knowledge Base (JSON)
- **Container:** Docker & Docker Compose

---

## 📁 Proje Yapısı

```
spring-ai-poc/
├── 📄 README.md                    # Bu dosya
├── 🐳 docker-compose.yml           # Servis yapılandırması
├── 🎨 Modelfile                    # Özel model tanımı
├── 📦 pom.xml                      # Maven bağımlılıkları
│
├── 📂 src/                         # Java kaynak kodları
│   ├── main/java/.../
│   │   ├── controller/            # REST API endpoints
│   │   ├── service/               # İş mantığı (RAG dahil)
│   │   ├── model/                 # Veri modelleri
│   │   └── ...
│   └── main/resources/
│       ├── application.properties
│       └── fashion-knowledge-base.json  # RAG bilgi bankası
│
├── 📂 docs/                        # Dokümantasyon
│   ├── INDEX.md                   # Dokümantasyon indeksi
│   ├── QUICKSTART.md              # Hızlı başlangıç
│   ├── USAGE_GUIDE.md             # Detaylı kullanım
│   ├── FINE_TUNING_GUIDE.md       # Model eğitimi
│   └── PROJECT_STRUCTURE.md       # Proje yapısı
│
├── 📂 scripts/                     # Yardımcı scriptler
│   ├── setup/                     # Kurulum scriptleri
│   │   ├── create-custom-model.*
│   │   └── setup-ollama.*
│   └── finetuning/                # Fine-tuning araçları
│       ├── prepare_dataset.py
│       └── test_finetuned_model.py
```

---

## ⚙️ Yapılandırma

### Model Değiştirme

```properties
# src/main/resources/application.properties
ollama.model=fashion-expert    # Özel model (varsayılan)
# ollama.model=llava           # Base model
```

### Performans Ayarları

```dockerfile
# Modelfile içinde
PARAMETER temperature 0.7      # Yaratıcılık (0-1)
PARAMETER top_p 0.9           # Çeşitlilik
PARAMETER num_ctx 4096        # Context boyutu
```

---

## 🐛 Sorun Giderme

### Model Yüklenemedi

```bash
# Model durumunu kontrol et
docker exec fashion-ai-ollama ollama list

# Model'i manuel oluştur
./scripts/setup/create-custom-model.ps1
```

### API Başlamıyor

```bash
# Log'ları kontrol et
docker logs fashion-api-service -f

# Servisleri yeniden başlat
docker-compose restart
```

### Çok Yavaş

```bash
# GPU kullanımını kontrol et
docker exec fashion-ai-ollama nvidia-smi

# CPU için: docker-compose.yml'den GPU ayarlarını kaldırın
```

➡️ **Daha fazla:** [docs/USAGE_GUIDE.md - Sorun Giderme](docs/USAGE_GUIDE.md)

---

## 📊 API Dokümantasyonu

### Endpoint: `POST /api/outfit/recommend`

**Request:**
```bash
Content-Type: multipart/form-data
images: MultipartFile[] (max 10 adet)
```

**Response:**
```json
{
  "success": true,
  "recommendation": "Lacivert pantolon ve beyaz gömlek...",
  "selectedItems": ["Resim 1", "Resim 3"],
  "reasoning": "Renk uyumu mükemmel...",
  "error": null
}
```

---

## 🤝 Katkıda Bulunma

1. Fork edin
2. Feature branch oluşturun (`git checkout -b feature/amazing`)
3. Commit edin (`git commit -m 'Add feature'`)
4. Push edin (`git push origin feature/amazing`)
5. Pull Request açın

---

## 📝 Lisans

Bu proje MIT lisansı altında lisanslanmıştır.

---

## 🌟 Öne Çıkan Özellikler

- ✅ **Gizlilik:** Tüm işlemler lokal - verileriniz güvende
- ✅ **Esneklik:** 3 farklı AI yaklaşımı - ihtiyacınıza göre seçin
- ✅ **Kolay Kurulum:** Tek komutla hazır
- ✅ **Production-Ready:** Docker, RAG sistemi, dokümantasyon
- ✅ **Türkçe Destek:** Hem AI hem de dokümantasyon

---

<div align="center">

**Made with ❤️ using Spring Boot & Ollama AI**

[🚀 Başlangıç](docs/QUICKSTART.md) • [📖 Dokümantasyon](docs/) • [🐛 Issues](../../issues) • [💬 Discussions](../../discussions)

</div>
