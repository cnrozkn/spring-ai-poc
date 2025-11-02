#!/usr/bin/env python3
"""
Fashion Dataset Hazırlama Script'i
Görsellerinizi ve açıklamalarınızı LLaVA formatına dönüştürür.
"""

import json
import os
from pathlib import Path
from typing import List, Dict
import argparse


def create_conversation(image_path: str, question: str, answer: str, conversation_id: str) -> Dict:
    """
    Tek bir konuşma örneği oluşturur
    """
    return {
        "id": conversation_id,
        "image": image_path,
        "conversations": [
            {
                "from": "human",
                "value": f"<image>\n{question}"
            },
            {
                "from": "gpt",
                "value": answer
            }
        ]
    }


def load_annotations_from_csv(csv_path: str) -> List[Dict]:
    """
    CSV dosyasından annotations yükler
    Format: image_path, question, answer
    """
    import csv
    
    annotations = []
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for idx, row in enumerate(reader):
            conv = create_conversation(
                image_path=row['image_path'],
                question=row['question'],
                answer=row['answer'],
                conversation_id=f"fashion_{idx:06d}"
            )
            annotations.append(conv)
    
    return annotations


def generate_sample_dataset(output_dir: str, num_samples: int = 10):
    """
    Örnek veri seti oluşturur (template olarak)
    """
    samples = []
    
    questions = [
        "Bu kıyafetler hakkında ne düşünüyorsun? Nasıl bir kombin önerirsin?",
        "Hangi renk üst bu pantolon ile uyumlu olur?",
        "Bu kombinle hangi ortamlara gidilebilir?",
        "Bu kıyafetlerin stil uyumu nasıl?",
        "Bu renklerin uyumu hakkında ne söylersin?",
    ]
    
    answers = [
        "Lacivert pantolon ve beyaz gömlek klasik bir iş kombinasyonu oluşturur. Renk uyumu mükemmel, lacivert ve beyaz her zaman şık bir seçimdir.",
        "Bu pantolon ile beyaz, açık mavi veya bej renkte bir üst mükemmel uyum sağlar. Nötr renkler her zaman güvenli bir seçimdir.",
        "Bu kombin özellikle ofis ortamında, iş toplantılarında veya yarı resmi etkinliklerde rahatlıkla giyilebilir.",
        "Slim fit pantolon ve regular fit gömlek dengeli bir silüet oluşturur. Modern ve şık bir görünüm sağlar.",
        "Renk paleti iyi seçilmiş. Ton uyumu mükemmel ve göze hoş geliyor. Kontrast dengeli şekilde kullanılmış.",
    ]
    
    for i in range(num_samples):
        sample = create_conversation(
            image_path=f"images/outfit_{i:03d}.jpg",
            question=questions[i % len(questions)],
            answer=answers[i % len(answers)],
            conversation_id=f"fashion_{i:06d}"
        )
        samples.append(sample)
    
    output_path = Path(output_dir) / "sample_dataset.json"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(samples, f, ensure_ascii=False, indent=2)
    
    print(f"✅ {num_samples} örnek veri {output_path} konumuna kaydedildi")
    print(f"\n📝 Şimdi yapmanız gerekenler:")
    print(f"1. Görsellerinizi '{output_dir}/images/' klasörüne koyun")
    print(f"2. {output_path} dosyasını düzenleyerek gerçek verilerinizi ekleyin")
    print(f"3. 'image_path' alanlarını güncelleyin")
    print(f"4. 'question' ve 'answer' alanlarını kendi verilerinizle doldurun")


def validate_dataset(dataset_path: str, image_folder: str) -> bool:
    """
    Veri seti geçerliliğini kontrol eder
    """
    with open(dataset_path, 'r', encoding='utf-8') as f:
        dataset = json.load(f)
    
    print(f"🔍 Veri seti kontrol ediliyor...")
    print(f"   Toplam örnek sayısı: {len(dataset)}")
    
    errors = []
    warnings = []
    
    for idx, item in enumerate(dataset):
        # Zorunlu alanlar
        if 'id' not in item:
            errors.append(f"Örnek {idx}: 'id' alanı eksik")
        if 'image' not in item:
            errors.append(f"Örnek {idx}: 'image' alanı eksik")
        if 'conversations' not in item:
            errors.append(f"Örnek {idx}: 'conversations' alanı eksik")
        
        # Görsel dosyası var mı?
        if 'image' in item:
            image_path = Path(image_folder) / item['image']
            if not image_path.exists():
                warnings.append(f"Örnek {idx}: Görsel bulunamadı: {image_path}")
        
        # Konuşma formatı doğru mu?
        if 'conversations' in item:
            convs = item['conversations']
            if len(convs) < 2:
                warnings.append(f"Örnek {idx}: En az 2 mesaj (human+gpt) olmalı")
            
            if convs[0].get('from') != 'human':
                errors.append(f"Örnek {idx}: İlk mesaj 'human' olmalı")
            if convs[1].get('from') != 'gpt':
                errors.append(f"Örnek {idx}: İkinci mesaj 'gpt' olmalı")
            
            if '<image>' not in convs[0].get('value', ''):
                warnings.append(f"Örnek {idx}: Human mesajında '<image>' token'ı eksik")
    
    # Sonuçları göster
    if errors:
        print(f"\n❌ {len(errors)} HATA bulundu:")
        for error in errors[:10]:  # İlk 10 hatayı göster
            print(f"   - {error}")
    
    if warnings:
        print(f"\n⚠️  {len(warnings)} UYARI:")
        for warning in warnings[:10]:  # İlk 10 uyarıyı göster
            print(f"   - {warning}")
    
    if not errors and not warnings:
        print(f"\n✅ Veri seti geçerli! Fine-tuning için hazır.")
        return True
    elif not errors:
        print(f"\n⚠️  Veri seti kullanılabilir ama bazı uyarılar var.")
        return True
    else:
        print(f"\n❌ Veri setinde hatalar var. Düzeltmeden kullanılamaz.")
        return False


def split_dataset(dataset_path: str, train_ratio: float = 0.8, output_dir: str = "."):
    """
    Veri setini train/validation olarak böler
    """
    with open(dataset_path, 'r', encoding='utf-8') as f:
        dataset = json.load(f)
    
    import random
    random.shuffle(dataset)
    
    split_idx = int(len(dataset) * train_ratio)
    train_data = dataset[:split_idx]
    val_data = dataset[split_idx:]
    
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    train_path = output_dir / "train.json"
    val_path = output_dir / "val.json"
    
    with open(train_path, 'w', encoding='utf-8') as f:
        json.dump(train_data, f, ensure_ascii=False, indent=2)
    
    with open(val_path, 'w', encoding='utf-8') as f:
        json.dump(val_data, f, ensure_ascii=False, indent=2)
    
    print(f"✅ Veri seti bölündü:")
    print(f"   Train: {len(train_data)} örnek → {train_path}")
    print(f"   Validation: {len(val_data)} örnek → {val_path}")


def main():
    parser = argparse.ArgumentParser(description="Fashion Dataset Hazırlama")
    parser.add_argument('--mode', choices=['sample', 'validate', 'split', 'from-csv'], 
                       required=True, help='İşlem modu')
    parser.add_argument('--input', type=str, help='Girdi dosyası (CSV veya JSON)')
    parser.add_argument('--output', type=str, default='data/fashion_dataset', 
                       help='Çıktı klasörü')
    parser.add_argument('--images', type=str, default='data/fashion_dataset/images',
                       help='Görsellerin bulunduğu klasör')
    parser.add_argument('--num-samples', type=int, default=10,
                       help='Oluşturulacak örnek sayısı')
    parser.add_argument('--train-ratio', type=float, default=0.8,
                       help='Train veri oranı (0-1)')
    
    args = parser.parse_args()
    
    if args.mode == 'sample':
        print("🎨 Örnek veri seti oluşturuluyor...")
        generate_sample_dataset(args.output, args.num_samples)
    
    elif args.mode == 'validate':
        if not args.input:
            print("❌ --input parametresi gerekli")
            return
        validate_dataset(args.input, args.images)
    
    elif args.mode == 'split':
        if not args.input:
            print("❌ --input parametresi gerekli")
            return
        split_dataset(args.input, args.train_ratio, args.output)
    
    elif args.mode == 'from-csv':
        if not args.input:
            print("❌ --input parametresi gerekli")
            return
        print("📊 CSV'den veri seti oluşturuluyor...")
        annotations = load_annotations_from_csv(args.input)
        output_path = Path(args.output) / "dataset.json"
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(annotations, f, ensure_ascii=False, indent=2)
        print(f"✅ {len(annotations)} örnek {output_path} konumuna kaydedildi")


if __name__ == '__main__':
    main()

