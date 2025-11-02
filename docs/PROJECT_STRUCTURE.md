# 📁 Proje Yapısı

Organize edilmiş Fashion AI proje yapısı.

## 📂 Root Dizin

```
spring-ai-poc/
├── 📄 README.md                    # Ana dokümantasyon
├── 🐳 docker-compose.yml           # Docker servis yapılandırması
├── 🐳 Dockerfile                   # Spring Boot container
├── 🎨 Modelfile                    # Fashion-Expert model tanımı
├── 📦 pom.xml                      # Maven bağımlılıkları
└── 🚫 .gitignore                   # Git ignore kuralları
```

---

## 📂 src/ - Kaynak Kod

```
src/
└── main/
    ├── java/com/example/fashionai/
    │   ├── FashionOutfitAiApplication.java     # Ana uygulama
    │   │
    │   ├── controller/
    │   │   └── OutfitController.java           # REST API endpoints
    │   │
    │   ├── service/
    │   │   ├── OutfitRecommendationService.java    # Ana AI servisi
    │   │   └── FashionKnowledgeService.java        # RAG servisi
    │   │
    │   ├── model/
    │   │   └── FashionKnowledge.java           # Veri modelleri
    │   │
    │   ├── client/
    │   │   └── OllamaClient.java               # Ollama API client
    │   │
    │   ├── config/
    │   │   └── OllamaConfig.java               # Yapılandırma
    │   │
    │   └── dto/
    │       ├── OllamaRequest.java
    │       ├── OllamaResponse.java
    │       └── OutfitRecommendationResponse.java
    │
    └── resources/
        ├── application.properties
        └── fashion-knowledge-base.json         # RAG bilgi bankası
```

---

## 📂 docs/ - Dokümantasyon

```
docs/
├── 📚 INDEX.md                     # Dokümantasyon indeksi
├── 🚀 QUICKSTART.md                # Hızlı başlangıç
├── 📖 USAGE_GUIDE.md               # Kapsamlı kullanım
├── 🎓 FINE_TUNING_GUIDE.md         # Model eğitimi
└── 📁 PROJECT_STRUCTURE.md         # Bu dosya
```

**Kullanım:**
- Yeni kullanıcı → QUICKSTART.md
- API kullanımı → USAGE_GUIDE.md
- Model eğitimi → FINE_TUNING_GUIDE.md
- Proje yapısı → PROJECT_STRUCTURE.md

---

## 📂 scripts/ - Yardımcı Scriptler

```
scripts/
├── setup/                          # Kurulum
│   ├── create-custom-model.ps1
│   ├── create-custom-model.sh
│   ├── setup-ollama.ps1
│   └── setup-ollama.sh
│
└── finetuning/                     # Fine-tuning araçları
    ├── prepare_dataset.py
    └── test_finetuned_model.py
```

**Kullanım:**
```bash
./scripts/setup/create-custom-model.ps1  # Windows
./scripts/setup/create-custom-model.sh   # Linux/Mac
python scripts/finetuning/prepare_dataset.py
```

---

## 🎯 Her Dosyanın Sorumluluğu

| Dosya | Açıklama |
|-------|----------|
| **README.md** | Proje genel bakış, hızlı başlangıç linki |
| **QUICKSTART.md** | 5 dakikada çalıştırma adımları |
| **USAGE_GUIDE.md** | 3 AI yaklaşımı, API, konfigürasyon |
| **FINE_TUNING_GUIDE.md** | Model eğitimi detaylı rehber |
| **INDEX.md** | Tüm dokümantasyon haritası |
| **PROJECT_STRUCTURE.md** | Bu dosya - klasör organizasyonu |

---

## 💡 Best Practices

1. **Root dizini temiz tut** - Sadece temel dosyalar
2. **Dokümantasyon docs/** - Organize ve bulunabilir
3. **Scriptler kategorize** - setup vs. finetuning
4. **Git ignore kullan** - Build dosyaları ve IDE ayarları

---

**Son Güncelleme:** 2025-11-02  
**Versiyon:** 2.0.0
