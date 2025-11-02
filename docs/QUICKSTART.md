# ⚡ Hızlı Başlangıç

5 dakikada Fashion AI'yı çalıştırın!

## 📋 Gereksinimler

- ✅ Docker Desktop
- ✅ 8GB RAM
- ✅ 10GB disk

## 🚀 3 Adım

### 1️⃣ Başlatın

```bash
docker-compose up -d
```

İlk çalıştırma 10-20 dakika sürebilir (model indirme ~5GB)

### 2️⃣ Kontrol Edin

```bash
# Hazır mı?
curl http://localhost:8080/api/outfit/health
```

Çıktı: `{"status":"UP"}` ✅

### 3️⃣ Test Edin

```bash
curl -X POST http://localhost:8080/api/outfit/recommend \
  -F "images=@pantolon.jpg" \
  -F "images=@gomlek.jpg"
```

---

## 📊 Örnek Response

```json
{
  "success": true,
  "recommendation": "Lacivert pantolon ve beyaz gömlek...",
  "selectedItems": ["Resim 1", "Resim 2"],
  "reasoning": "Renk uyumu mükemmel..."
}
```

---

## 🎯 Sonraki Adımlar

- **Detaylı kullanım:** [USAGE_GUIDE.md](USAGE_GUIDE.md)
- **Model eğitimi:** [FINE_TUNING_GUIDE.md](FINE_TUNING_GUIDE.md)
- **Proje yapısı:** [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)

---

## ❓ Sorun mu Yaşıyorsunuz?

| Sorun | Çözüm |
|-------|-------|
| Model yüklenmiyor | `docker logs fashion-ai-model-init -f` |
| API başlamıyor | `docker logs fashion-api-service -f` |
| Out of Memory | Docker Desktop → Settings → Memory → 8GB+ |

**Daha fazla:** [USAGE_GUIDE.md - Sorun Giderme](USAGE_GUIDE.md#-sorun-giderme)

---

## 🛑 Durdurma

```bash
docker-compose down        # Durdur
docker-compose down -v     # Durdur + Model sil
```

---

**Hazırsınız! 🎉**
