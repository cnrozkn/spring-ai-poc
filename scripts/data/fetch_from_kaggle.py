#!/usr/bin/env python3
"""
Kaggle'dan Fashion Knowledge Base Verisi Çekme Scripti

Bu script Kaggle'dan moda veri setlerini indirir ve 
fashion-knowledge-base.json formatına dönüştürür.
"""

import json
import csv
import os
import sys
from pathlib import Path
from typing import Dict, List, Any

# Renk eşleştirme tablosu (İngilizce -> Türkçe)
COLOR_TRANSLATION = {
    "navy": "Lacivert", "navy blue": "Lacivert",
    "white": "Beyaz",
    "black": "Siyah",
    "gray": "Gri", "grey": "Gri",
    "beige": "Bej", "cream": "Krem", "beige/cream": "Bej/Krem",
    "khaki": "Haki", "green": "Yeşil", "khaki/green": "Haki/Yeşil",
    "burgundy": "Bordo", "cherry": "Vişne", "burgundy/cherry": "Bordo/Vişne",
    "light blue": "Açık Mavi", "sky blue": "Açık Mavi",
    "brown": "Kahverengi",
    "pink": "Pembe",
    "orange": "Turuncu",
    "red": "Kırmızı",
    "yellow": "Sarı"
}

SEASON_TRANSLATION = {
    "spring": "İlkbahar",
    "summer": "Yaz",
    "fall": "Sonbahar", "autumn": "Sonbahar",
    "winter": "Kış"
}

OCCASION_TRANSLATION = {
    "business": "İş/Ofis", "office": "İş/Ofis", "work": "İş/Ofis",
    "casual": "Günlük", "daily": "Günlük",
    "formal": "Resmi Etkinlik",
    "date": "Randevu/Akşam Yemeği", "dinner": "Randevu/Akşam Yemeği",
    "sport": "Spor/Outdoor", "outdoor": "Spor/Outdoor"
}


def translate_color(color: str) -> str:
    """Renk adını Türkçe'ye çevirir"""
    color_lower = color.lower().strip()
    return COLOR_TRANSLATION.get(color_lower, color.title())


def translate_season(season: str) -> str:
    """Sezon adını Türkçe'ye çevirir"""
    season_lower = season.lower().strip()
    return SEASON_TRANSLATION.get(season_lower, season.title())


def translate_occasion(occasion: str) -> str:
    """Ortam adını Türkçe'ye çevirir"""
    occasion_lower = occasion.lower().strip()
    return OCCASION_TRANSLATION.get(occasion_lower, occasion.title())


def parse_list(value: str, separator: str = ",") -> List[str]:
    """String'i liste haline getirir"""
    if not value:
        return []
    return [item.strip() for item in value.split(separator) if item.strip()]


def download_kaggle_dataset(dataset_name: str, output_dir: str = "./kaggle_data") -> str:
    """
    Kaggle'dan veri seti indirir
    
    Args:
        dataset_name: "username/dataset-name" formatında
        output_dir: İndirilecek dizin
    
    Returns:
        İndirilen dosyaların bulunduğu dizin yolu
    """
    try:
        from kaggle.api.kaggle_api_extended import KaggleApi
        
        print(f"🔐 Kaggle API'ye bağlanılıyor...")
        api = KaggleApi()
        api.authenticate()
        
        os.makedirs(output_dir, exist_ok=True)
        print(f"📥 Dataset indiriliyor: {dataset_name}")
        api.dataset_download_files(dataset_name, path=output_dir, unzip=True)
        
        print(f"✅ Dataset başarıyla indirildi: {output_dir}")
        return output_dir
        
    except ImportError:
        print("❌ Kaggle API kurulu değil!")
        print("\n📦 Kurulum için:")
        print("   pip install kaggle")
        print("\n🔑 Kaggle API Token almak için:")
        print("   1. https://www.kaggle.com/settings sayfasına gidin")
        print("   2. 'Create New Token' butonuna tıklayın")
        print("   3. İndirilen kaggle.json dosyasını şu konuma yerleştirin:")
        print("      Windows: C:\\Users\\<username>\\.kaggle\\kaggle.json")
        print("      Linux/Mac: ~/.kaggle/kaggle.json")
        sys.exit(1)
        
    except Exception as e:
        print(f"❌ Kaggle indirme hatası: {e}")
        print("\n💡 Kontrol edin:")
        print("   - Kaggle API token doğru mu? (~/.kaggle/kaggle.json)")
        print("   - Dataset adı doğru mu? (format: username/dataset-name)")
        sys.exit(1)


def csv_to_knowledge_base(csv_path: str) -> Dict[str, Any]:
    """CSV dosyasını fashion-knowledge-base formatına dönüştürür"""
    knowledge_base = {
        "colorCombinations": [],
        "styleRules": [],
        "fabricCombinations": [],
        "seasonalRecommendations": [],
        "occasionGuidelines": [],
        "commonMistakes": [],
        "quickTips": []
    }
    
    print(f"📖 CSV dosyası okunuyor: {csv_path}")
    
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        
        for idx, row in enumerate(reader, start=1):
            # Kolon isimlerini normalize et (farklı isimlendirmeleri destekle)
            primary = row.get('primary_color') or row.get('primaryColor') or row.get('Primary Color') or row.get('color', '')
            complementary = row.get('complementary_colors') or row.get('complementaryColors') or row.get('complementary') or row.get('matches', '')
            avoid = row.get('avoid_colors') or row.get('avoidColors') or row.get('avoid') or row.get('clashes', '')
            description = row.get('description') or row.get('Description') or ''
            occasion = row.get('occasion') or row.get('occasions') or row.get('Occasion', '')
            
            if primary:
                knowledge_base["colorCombinations"].append({
                    "id": f"cc{idx:03d}",
                    "primaryColor": translate_color(primary),
                    "complementaryColors": [translate_color(c) for c in parse_list(complementary)],
                    "avoidColors": [translate_color(a) for a in parse_list(avoid)],
                    "description": description or f"{translate_color(primary)} için moda önerileri",
                    "occasion": [translate_occasion(o) for o in parse_list(occasion)]
                })
    
    return knowledge_base


def json_to_knowledge_base(json_path: str) -> Dict[str, Any]:
    """JSON dosyasını fashion-knowledge-base formatına dönüştürür"""
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Eğer zaten doğru formattaysa direkt döndür
    if "colorCombinations" in data:
        return data
    
    # Alternatif formatları dönüştür
    knowledge_base = {
        "colorCombinations": [],
        "styleRules": [],
        "fabricCombinations": [],
        "seasonalRecommendations": [],
        "occasionGuidelines": [],
        "commonMistakes": [],
        "quickTips": []
    }
    
    # "colors" key'i varsa dönüştür
    if "colors" in data:
        for idx, color_data in enumerate(data["colors"], 1):
            knowledge_base["colorCombinations"].append({
                "id": f"cc{idx:03d}",
                "primaryColor": translate_color(color_data.get("name", "")),
                "complementaryColors": [translate_color(c) for c in color_data.get("matches", [])],
                "avoidColors": [translate_color(a) for a in color_data.get("clashes", [])],
                "description": color_data.get("description", ""),
                "occasion": [translate_occasion(o) for o in color_data.get("occasions", [])]
            })
    
    return knowledge_base


def process_kaggle_files(data_dir: str) -> Dict[str, Any]:
    """İndirilen Kaggle dosyalarını işler"""
    knowledge_base = {
        "colorCombinations": [],
        "styleRules": [],
        "fabricCombinations": [],
        "seasonalRecommendations": [],
        "occasionGuidelines": [],
        "commonMistakes": [],
        "quickTips": []
    }
    
    data_path = Path(data_dir)
    
    # CSV dosyalarını bul ve işle
    csv_files = list(data_path.glob("*.csv"))
    if csv_files:
        print(f"📊 {len(csv_files)} CSV dosyası bulundu")
        for csv_file in csv_files:
            print(f"   İşleniyor: {csv_file.name}")
            csv_data = csv_to_knowledge_base(str(csv_file))
            knowledge_base["colorCombinations"].extend(csv_data["colorCombinations"])
    
    # JSON dosyalarını bul ve işle
    json_files = list(data_path.glob("*.json"))
    if json_files:
        print(f"📄 {len(json_files)} JSON dosyası bulundu")
        for json_file in json_files:
            print(f"   İşleniyor: {json_file.name}")
            json_data = json_to_knowledge_base(str(json_file))
            knowledge_base["colorCombinations"].extend(json_data["colorCombinations"])
    
    return knowledge_base


def main():
    if len(sys.argv) < 2:
        print("Kaggle'dan Fashion Knowledge Base Verisi Çekme\n")
        print("Kullanım:")
        print("  python fetch_from_kaggle.py <kaggle-dataset-name>")
        print("\nÖrnek:")
        print("  python fetch_from_kaggle.py username/dataset-name")
        print("\n💡 Kaggle'da dataset aramak için:")
        print("   https://www.kaggle.com/datasets?search=fashion")
        print("   https://www.kaggle.com/datasets?search=color+theory")
        sys.exit(1)
    
    dataset_name = sys.argv[1]
    
    # Dataset indir
    data_dir = download_kaggle_dataset(dataset_name)
    
    if not data_dir:
        sys.exit(1)
    
    # Dosyaları işle
    print("\n🔄 Dataset dosyaları işleniyor...")
    knowledge_base = process_kaggle_files(data_dir)
    
    # Çıktı dosyası
    output_file = "fashion-knowledge-base-kaggle.json"
    
    # Kaydet
    print(f"\n💾 Çıktı dosyası oluşturuluyor: {output_file}")
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(knowledge_base, f, ensure_ascii=False, indent=2)
    
    # İstatistikler
    print("\n📊 İstatistikler:")
    print(f"   Renk Kombinasyonları: {len(knowledge_base['colorCombinations'])}")
    print(f"   Stil Kuralları: {len(knowledge_base['styleRules'])}")
    print(f"   Kumaş Kombinasyonları: {len(knowledge_base['fabricCombinations'])}")
    print(f"   Sezon Önerileri: {len(knowledge_base['seasonalRecommendations'])}")
    print(f"   Ortam Rehberleri: {len(knowledge_base['occasionGuidelines'])}")
    
    print(f"\n✅ Tamamlandı!")
    print(f"\n💡 Sonraki adımlar:")
    print(f"   1. {output_file} dosyasını kontrol edin")
    print(f"   2. Gerekirse manuel düzenlemeler yapın")
    print(f"   3. src/main/resources/fashion-knowledge-base.json ile değiştirin")
    print(f"   4. docker-compose restart fashion-api ile uygulamayı yeniden başlatın")


if __name__ == "__main__":
    main()

