#!/usr/bin/env python3
"""
Fine-tuned LLaVA modelini test etme script'i
"""

import argparse
import json
from pathlib import Path
from typing import List, Dict
import base64
from io import BytesIO
from PIL import Image


def encode_image(image_path: str) -> str:
    """Resmi base64'e çevirir"""
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')


def test_with_ollama(model_name: str, image_path: str, prompt: str):
    """
    Ollama üzerinden modeli test eder
    """
    import requests
    
    image_base64 = encode_image(image_path)
    
    payload = {
        "model": model_name,
        "prompt": prompt,
        "images": [image_base64],
        "stream": False
    }
    
    print(f"🧪 Model test ediliyor: {model_name}")
    print(f"📷 Görsel: {image_path}")
    print(f"❓ Prompt: {prompt}\n")
    
    response = requests.post(
        "http://localhost:11434/api/generate",
        json=payload,
        timeout=300
    )
    
    if response.status_code == 200:
        result = response.json()
        answer = result.get('response', 'Cevap alınamadı')
        print(f"🤖 Model Cevabı:\n{answer}\n")
        print(f"⏱️  Süre: {result.get('eval_duration', 0) / 1e9:.2f} saniye")
        print(f"🔢 Token sayısı: {result.get('eval_count', 0)}")
        return answer
    else:
        print(f"❌ Hata: {response.status_code}")
        print(response.text)
        return None


def batch_test(model_name: str, test_file: str, output_file: str = None):
    """
    Toplu test yapar
    test_file format: JSON with [{"image": "path", "question": "...", "expected": "..."}]
    """
    with open(test_file, 'r', encoding='utf-8') as f:
        test_cases = json.load(f)
    
    results = []
    
    for idx, case in enumerate(test_cases):
        print(f"\n{'='*60}")
        print(f"Test {idx+1}/{len(test_cases)}")
        print(f"{'='*60}")
        
        answer = test_with_ollama(
            model_name=model_name,
            image_path=case['image'],
            prompt=case['question']
        )
        
        result = {
            "test_id": idx,
            "image": case['image'],
            "question": case['question'],
            "expected": case.get('expected', ''),
            "actual": answer,
            "passed": None  # Manuel değerlendirme gerekebilir
        }
        
        results.append(result)
    
    # Sonuçları kaydet
    if output_file:
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(results, f, ensure_ascii=False, indent=2)
        print(f"\n✅ Sonuçlar {output_file} dosyasına kaydedildi")
    
    return results


def compare_models(models: List[str], image_path: str, prompt: str):
    """
    Birden fazla modeli karşılaştırır
    """
    print(f"\n🔬 Model Karşılaştırması")
    print(f"📷 Görsel: {image_path}")
    print(f"❓ Prompt: {prompt}\n")
    
    results = {}
    
    for model in models:
        print(f"\n{'='*60}")
        print(f"Model: {model}")
        print(f"{'='*60}")
        answer = test_with_ollama(model, image_path, prompt)
        results[model] = answer
    
    print(f"\n{'='*60}")
    print("📊 KARŞILAŞTIRMA ÖZETİ")
    print(f"{'='*60}")
    
    for model, answer in results.items():
        print(f"\n🤖 {model}:")
        print(f"{answer[:200]}..." if len(answer) > 200 else answer)


def interactive_test(model_name: str):
    """
    İnteraktif test modu
    """
    print(f"🎮 İnteraktif Test Modu - Model: {model_name}")
    print("Çıkmak için 'quit' yazın\n")
    
    while True:
        image_path = input("📷 Görsel yolu: ").strip()
        if image_path.lower() == 'quit':
            break
        
        if not Path(image_path).exists():
            print("❌ Dosya bulunamadı!")
            continue
        
        prompt = input("❓ Sorunuz: ").strip()
        if prompt.lower() == 'quit':
            break
        
        print()
        test_with_ollama(model_name, image_path, prompt)
        print()


def main():
    parser = argparse.ArgumentParser(description="Fine-tuned model test")
    parser.add_argument('--model', type=str, default='fashion-expert',
                       help='Test edilecek model adı')
    parser.add_argument('--mode', choices=['single', 'batch', 'compare', 'interactive'],
                       default='single', help='Test modu')
    parser.add_argument('--image', type=str, help='Test görseli')
    parser.add_argument('--prompt', type=str, 
                       default='Bu kıyafetler hakkında ne düşünüyorsun? Kombin önerisi ver.',
                       help='Test prompt')
    parser.add_argument('--test-file', type=str, help='Toplu test dosyası (JSON)')
    parser.add_argument('--output', type=str, help='Çıktı dosyası')
    parser.add_argument('--compare-models', nargs='+', help='Karşılaştırılacak modeller')
    
    args = parser.parse_args()
    
    if args.mode == 'single':
        if not args.image:
            print("❌ --image parametresi gerekli")
            return
        test_with_ollama(args.model, args.image, args.prompt)
    
    elif args.mode == 'batch':
        if not args.test_file:
            print("❌ --test-file parametresi gerekli")
            return
        batch_test(args.model, args.test_file, args.output)
    
    elif args.mode == 'compare':
        if not args.image or not args.compare_models:
            print("❌ --image ve --compare-models parametreleri gerekli")
            return
        compare_models(args.compare_models, args.image, args.prompt)
    
    elif args.mode == 'interactive':
        interactive_test(args.model)


if __name__ == '__main__':
    main()

