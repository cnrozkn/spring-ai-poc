# 📥 Kaggle'dan Veri Çekme

Bu script Kaggle'dan moda veri setlerini indirir ve `fashion-knowledge-base.json` formatına dönüştürür.

## 🚀 Kurulum

### 1. Kaggle API Kurulumu

```bash
pip install kaggle
```

### 2. Kaggle API Token Alma

1. **Kaggle hesabınıza giriş yapın:** https://www.kaggle.com
2. **Settings sayfasına gidin:** https://www.kaggle.com/settings
3. **"Create New Token"** butonuna tıklayın
4. İndirilen `kaggle.json` dosyasını şu konuma yerleştirin:
   - **Windows:** `C:\Users\<username>\.kaggle\kaggle.json`
   - **Linux/Mac:** `~/.kaggle/kaggle.json`

### 3. Dosya İzinleri (Linux/Mac)

```bash
chmod 600 ~/.kaggle/kaggle.json
```

## 📖 Kullanım

### Temel Kullanım

```bash
python scripts/data/fetch_from_kaggle.py <kaggle-dataset-name>
```

### Örnek

```bash
python scripts/data/fetch_from_kaggle.py username/fashion-color-combinations
```

## 🔍 Kaggle'da Dataset Bulma

### Popüler Arama Terimleri

1. **Fashion datasets:**
   - https://www.kaggle.com/datasets?search=fashion
   - https://www.kaggle.com/datasets?search=style

2. **Color theory datasets:**
   - https://www.kaggle.com/datasets?search=color+theory
   - https://www.kaggle.com/datasets?search=color+combinations

3. **Fashion recommendations:**
   - https://www.kaggle.com/datasets?search=fashion+recommendation
   - https://www.kaggle.com/datasets?search=outfit

### Dataset Adı Formatı

Kaggle dataset adı şu formatta olmalıdır:
```
username/dataset-name
```

Örnekler:
- `imtkaggleteam/fashion-colors`
- `johnsmith/style-recommendations`
- `fashionexpert/color-combinations`

## 📊 Desteklenen Formatlar

Script şu formatları otomatik olarak tanır ve dönüştürür:

### CSV Formatı

**Desteklenen kolon isimleri:**
- `primary_color`, `primaryColor`, `Primary Color`, `color`
- `complementary_colors`, `complementaryColors`, `complementary`, `matches`
- `avoid_colors`, `avoidColors`, `avoid`, `clashes`
- `description`, `Description`
- `occasion`, `occasions`, `Occasion`

**Örnek CSV:**
```csv
primary_color,complementary_colors,avoid_colors,description,occasion
Navy,White LightBlue,Black Brown,Classic color,Business Casual
White,Navy Black,,"Universal color",Business Casual
```

### JSON Formatı

**Standart format (zaten doğru formattaysa):**
```json
{
  "colorCombinations": [
    {
      "id": "cc001",
      "primaryColor": "Lacivert",
      ...
    }
  ]
}
```

**Alternatif format:**
```json
{
  "colors": [
    {
      "name": "Navy",
      "matches": ["White", "LightBlue"],
      "clashes": ["Black"],
      "occasions": ["Business", "Casual"]
    }
  ]
}
```

## 🔄 İş Akışı

1. **Dataset İndirme:** Kaggle'dan veri seti indirilir
2. **Otomatik Tanıma:** CSV veya JSON dosyaları otomatik bulunur
3. **Dönüştürme:** Veriler standart formata çevrilir
4. **Çeviri:** İngilizce terimler Türkçe'ye çevrilir
5. **Çıktı:** `fashion-knowledge-base-kaggle.json` dosyası oluşturulur

## ⚙️ Çıktı

Script `fashion-knowledge-base-kaggle.json` dosyası oluşturur.

**Sonraki Adımlar:**

1. **Kontrol:** Çıktı dosyasını açıp kontrol edin
2. **Düzenleme:** Gerekirse manuel düzenlemeler yapın
3. **Değiştirme:** 
   ```bash
   # Windows
   copy fashion-knowledge-base-kaggle.json src\main\resources\fashion-knowledge-base.json
   
   # Linux/Mac
   cp fashion-knowledge-base-kaggle.json src/main/resources/fashion-knowledge-base.json
   ```
4. **Yeniden Başlat:**
   ```bash
   docker-compose restart fashion-api
   ```

## ⚠️ Önemli Notlar

1. **Otomatik Çeviri:** İngilizce renk/sezon/ortam adları Türkçe'ye çevrilir
2. **Manuel Kontrol:** Çıktı dosyasını mutlaka kontrol edin
3. **Backup:** Mevcut `fashion-knowledge-base.json` dosyasını yedekleyin
4. **Format Uyumluluğu:** Bazı dataset'ler format gereksinimlerine tam uymayabilir

## 🐛 Sorun Giderme

### "Kaggle API kurulu değil" Hatası

```bash
pip install kaggle
```

### "Authentication failed" Hatası

1. `kaggle.json` dosyasının doğru konumda olduğundan emin olun
2. Token'ın geçerli olduğundan emin olun (Kaggle settings'den yeni token oluşturun)
3. Dosya izinlerini kontrol edin (Linux/Mac: `chmod 600`)

### "Dataset not found" Hatası

1. Dataset adının doğru formatta olduğundan emin olun (`username/dataset-name`)
2. Dataset'in public olduğundan emin olun
3. Kaggle'da dataset'i manuel olarak kontrol edin

### Veri Formatı Hatası

Script farklı kolon isimlerini destekler, ancak bazen dataset formatı uyumsuz olabilir. Bu durumda:
1. CSV dosyasını manuel olarak kontrol edin
2. Kolon isimlerini script'in beklediği formata uyarlayın
3. Veya CSV'yi önce düzenleyip sonra script'i çalıştırın

## 📚 Örnek Dataset'ler

### Önerilen Dataset Arama Terimleri

- `fashion color combinations`
- `style recommendations`
- `color theory fashion`
- `outfit matching`
- `wardrobe color palette`

### Kaggle'da Dataset Arama

1. https://www.kaggle.com/datasets adresine gidin
2. Arama kutusuna terimlerinizi yazın
3. Dataset'i seçin
4. Dataset sayfasında "Copy API command" butonuna tıklayın
5. Komuttaki dataset adını kopyalayın

Örnek:
```
kaggle datasets download -d username/dataset-name
```
Buradaki `username/dataset-name` kısmını script'e parametre olarak verin.

