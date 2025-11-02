# 🎓 LLaVA Model Fine-Tuning Rehberi

Bu rehber, LLaVA modelini kendi moda veri setinizle fine-tune etmeniz için adım adım talimatlar içerir.

## ⚠️ Önemli Uyarılar

- **Zorluk Seviyesi**: İleri/Uzman
- **Süre**: 3-7 gün (veri hazırlığı + eğitim)
- **Maliyet**: GPU kiralama gerekebilir ($100-500)
- **Gerekli Bilgi**: Python, PyTorch, Deep Learning temelleri

## 📋 Donanım Gereksinimleri

### Minimum (Çok Yavaş)
- **GPU**: NVIDIA RTX 3090 (24GB VRAM)
- **RAM**: 32GB
- **Disk**: 500GB SSD
- **Süre**: ~5-7 gün

### Önerilen
- **GPU**: NVIDIA A100 (40GB VRAM) veya 4x RTX 4090
- **RAM**: 64GB
- **Disk**: 1TB NVMe SSD
- **Süre**: ~1-2 gün

### Cloud Alternatifler
- **AWS**: p3.8xlarge veya p4d.24xlarge
- **Google Cloud**: a2-highgpu-8g
- **Lambda Labs**: 8x A100
- **RunPod**: A100 instances

## 📦 Gerekli Yazılımlar

```bash
# Python 3.10 veya üstü
python --version

# CUDA 11.8 veya 12.1
nvidia-smi

# Git LFS (büyük dosyalar için)
git lfs install
```

## 🗂️ 1. Veri Seti Hazırlığı

### Veri Seti Formatı

LLaVA fine-tuning için görsel-metin çiftleri gerekir. Format:

```json
[
  {
    "id": "outfit_001",
    "image": "images/outfit_001.jpg",
    "conversations": [
      {
        "from": "human",
        "value": "<image>\nBu kıyafetler hakkında ne düşünüyorsun? Nasıl bir kombin önerirsin?"
      },
      {
        "from": "gpt",
        "value": "Bu görseldeki lacivert pantolon ve beyaz gömlek klasik bir iş kombinasyonu oluşturur. Renk uyumu mükemmel, lacivert ve beyaz her zaman şık bir seçimdir. Bu kombini ofis ortamında veya resmi toplantılarda rahatlıkla giyebilirsiniz. Pantolonun slim fit kesimi modern bir görünüm sağlarken, beyaz gömlek temiz ve profesyonel bir hava katar."
      }
    ]
  },
  {
    "id": "outfit_002",
    "image": "images/outfit_002.jpg",
    "conversations": [
      {
        "from": "human",
        "value": "<image>\nHangi renk üst bu pantolon ile uyumlu olur?"
      },
      {
        "from": "gpt",
        "value": "Haki renkli bu pantolon ile beyaz, krem, lacivert veya açık mavi renkli üstler mükemmel uyum sağlar. Haki doğal bir renktir ve nötr tonlarla harika çalışır. Özellikle beyaz veya krem rengi bir gömlek ile rahat ama şık bir günlük görünüm elde edebilirsiniz."
      }
    ]
  }
]
```

### Veri Toplama Stratejileri

#### 1. Kendi Fotoğraflarınız
- E-ticaret sitelerinden ürün görselleri
- Moda bloglarından kombinler
- Instagram/Pinterest'ten stil önerileri
- **Önemli**: Telif haklarına dikkat edin!

#### 2. Public Veri Setleri
- **Fashion-MNIST**: Temel kıyafet sınıflandırma
- **DeepFashion**: Büyük moda veri seti
- **ModaNet**: Ürün segmentasyonu
- **FFHQ**: Yüz ve stil analizi

#### 3. Sentetik Veri Üretimi
- Stable Diffusion ile kıyafet görselleri oluşturma
- Midjourney ile outfit kombinasyonları
- DALL-E 3 ile çeşitli stil örnekleri

### Veri Etiketleme

Manuel olarak 500-1000 görsel için açıklamalar yazın:

```python
# annotation_helper.py
import json
from pathlib import Path

def create_annotation(image_path, question, answer):
    return {
        "id": Path(image_path).stem,
        "image": image_path,
        "conversations": [
            {"from": "human", "value": f"<image>\n{question}"},
            {"from": "gpt", "value": answer}
        ]
    }

# Örnek kullanım
annotations = []
annotations.append(create_annotation(
    "images/outfit_001.jpg",
    "Bu kombinle ilgili önerilerin neler?",
    "Lacivert pantolon ve beyaz gömlek klasik bir iş kombinasyonu..."
))

with open('dataset.json', 'w', encoding='utf-8') as f:
    json.dump(annotations, f, ensure_ascii=False, indent=2)
```

### Minimum Veri Seti Boyutu

- **Çok Küçük Değişiklik**: 100-500 örnek
- **İyi Sonuçlar**: 1,000-5,000 örnek
- **Profesyonel Kalite**: 10,000+ örnek

## 🛠️ 2. LLaVA Fine-Tuning Ortamı Kurulumu

### Adım 1: LLaVA Deposunu Klonlama

```bash
git clone https://github.com/haotian-liu/LLaVA.git
cd LLaVA
```

### Adım 2: Conda Ortamı Oluşturma

```bash
conda create -n llava python=3.10 -y
conda activate llava

pip install --upgrade pip
pip install -e .
```

### Adım 3: Bağımlılıkları Yükleme

```bash
pip install torch==2.1.0 torchvision==0.16.0 torchaudio==2.1.0 --index-url https://download.pytorch.org/whl/cu118
pip install transformers==4.36.2
pip install tokenizers==0.15.0
pip install sentencepiece==0.1.99
pip install accelerate==0.25.0
pip install peft==0.7.1
pip install bitsandbytes==0.41.3
pip install deepspeed==0.12.6
pip install ninja
pip install flash-attn --no-build-isolation
```

### Adım 4: Veri Setini Hazırlama

```bash
mkdir -p data/fashion_dataset/images
# Görsellerinizi images/ klasörüne kopyalayın
# dataset.json dosyanızı data/fashion_dataset/ klasörüne koyun
```

## 🚀 3. Fine-Tuning İşlemi

### Script Hazırlama

`finetune_llava_fashion.sh` dosyası oluşturun:

```bash
#!/bin/bash

# Çoklu GPU için
export CUDA_VISIBLE_DEVICES=0,1,2,3

# Model ve veri yolları
MODEL_PATH="liuhaotian/llava-v1.6-vicuna-7b"  # veya 13b
DATA_PATH="data/fashion_dataset/dataset.json"
IMAGE_FOLDER="data/fashion_dataset/images"
OUTPUT_DIR="outputs/fashion-llava-v1"

# Fine-tuning parametreleri
deepspeed llava/train/train_mem.py \
    --deepspeed scripts/zero3.json \
    --model_name_or_path $MODEL_PATH \
    --version v1 \
    --data_path $DATA_PATH \
    --image_folder $IMAGE_FOLDER \
    --vision_tower openai/clip-vit-large-patch14-336 \
    --mm_projector_type mlp2x_gelu \
    --mm_vision_select_layer -2 \
    --mm_use_im_start_end False \
    --mm_use_im_patch_token False \
    --image_aspect_ratio pad \
    --group_by_modality_length True \
    --bf16 True \
    --output_dir $OUTPUT_DIR \
    --num_train_epochs 3 \
    --per_device_train_batch_size 4 \
    --per_device_eval_batch_size 4 \
    --gradient_accumulation_steps 4 \
    --evaluation_strategy "no" \
    --save_strategy "steps" \
    --save_steps 500 \
    --save_total_limit 3 \
    --learning_rate 2e-5 \
    --weight_decay 0. \
    --warmup_ratio 0.03 \
    --lr_scheduler_type "cosine" \
    --logging_steps 1 \
    --tf32 True \
    --model_max_length 2048 \
    --gradient_checkpointing True \
    --dataloader_num_workers 4 \
    --lazy_preprocess True \
    --report_to wandb
```

### Parametrelerin Açıklaması

| Parametre | Açıklama | Önerilen Değer |
|-----------|----------|----------------|
| `num_train_epochs` | Eğitim döngüsü sayısı | 3-5 |
| `learning_rate` | Öğrenme hızı | 1e-5 to 2e-5 |
| `per_device_train_batch_size` | GPU başına batch size | 2-4 (VRAM'e göre) |
| `gradient_accumulation_steps` | Gradient biriktirme | 4-8 |
| `save_steps` | Kaç adımda bir kayıt | 500-1000 |

### Fine-Tuning'i Başlatma

```bash
chmod +x finetune_llava_fashion.sh
./finetune_llava_fashion.sh
```

### Eğitim Sürecini İzleme

```bash
# TensorBoard ile (opsiyonel)
tensorboard --logdir outputs/fashion-llava-v1

# Weights & Biases ile (önerilen)
wandb login
# Script çalışırken W&B dashboard'unda izleyin
```

## 🧪 4. Model Test ve Değerlendirme

### Eğitilmiş Modeli Test Etme

```python
# test_finetuned_model.py
from llava.model.builder import load_pretrained_model
from llava.mm_utils import get_model_name_from_path
from llava.eval.run_llava import eval_model

model_path = "outputs/fashion-llava-v1"
tokenizer, model, image_processor, context_len = load_pretrained_model(
    model_path=model_path,
    model_base=None,
    model_name=get_model_name_from_path(model_path)
)

# Test resmi
args = type('Args', (), {
    "model_path": model_path,
    "model_base": None,
    "model_name": get_model_name_from_path(model_path),
    "query": "Bu kıyafetler hakkında ne düşünüyorsun? Kombin önerisi ver.",
    "conv_mode": None,
    "image_file": "test_images/outfit_test.jpg",
    "sep": ",",
    "temperature": 0.7,
    "top_p": None,
    "num_beams": 1,
    "max_new_tokens": 512
})()

eval_model(args)
```

### Model Dönüştürme (Ollama için)

```bash
# 1. GGUF formatına dönüştürme
python convert_llava_to_gguf.py \
    --model-path outputs/fashion-llava-v1 \
    --output-path fashion-llava.gguf \
    --quantize q4_0

# 2. Ollama Modelfile oluşturma
cat > FashionModelfile <<EOF
FROM ./fashion-llava.gguf

PARAMETER temperature 0.7
PARAMETER top_p 0.9
PARAMETER top_k 40

SYSTEM """
Sen uzman bir moda danışmanısın ve özellikle erkek giyim kombinasyonları konusunda eğitildin.
"""
EOF

# 3. Ollama'ya import etme
ollama create fashion-llava-custom -f FashionModelfile
```

## 📊 5. LoRA ile Hafif Fine-Tuning (Alternatif)

Daha az kaynak gerektiren bir yöntem:

### LoRA Fine-Tuning Script

```bash
#!/bin/bash

# lora_finetune.sh
deepspeed llava/train/train_mem.py \
    --lora_enable True \
    --lora_r 128 \
    --lora_alpha 256 \
    --lora_dropout 0.05 \
    --mm_projector_lr 2e-5 \
    --model_name_or_path liuhaotian/llava-v1.6-vicuna-7b \
    --version v1 \
    --data_path data/fashion_dataset/dataset.json \
    --image_folder data/fashion_dataset/images \
    --vision_tower openai/clip-vit-large-patch14-336 \
    --mm_projector_type mlp2x_gelu \
    --bf16 True \
    --output_dir outputs/fashion-llava-lora \
    --num_train_epochs 5 \
    --per_device_train_batch_size 8 \
    --gradient_accumulation_steps 2 \
    --learning_rate 2e-4 \
    --weight_decay 0. \
    --warmup_ratio 0.03 \
    --lr_scheduler_type "cosine" \
    --logging_steps 1 \
    --model_max_length 2048 \
    --gradient_checkpointing True
```

**LoRA Avantajları:**
- ✅ Çok daha az GPU belleği gerekir (8GB VRAM yeterli olabilir)
- ✅ Daha hızlı eğitim
- ✅ Sadece adapter'ları saklar (~100-500MB)
- ✅ Orijinal modele zarar vermez

**LoRA Dezavantajları:**
- ❌ Full fine-tuning kadar güçlü değil
- ❌ Çok radikal değişiklikler yapılamaz

## 📈 6. Sonuçları Değerlendirme

### Metrikler

```python
# evaluate_model.py
import json
from collections import defaultdict

def calculate_metrics(predictions, ground_truth):
    """
    Fashion-specific metrikleri hesapla
    """
    metrics = {
        "color_accuracy": 0,
        "style_accuracy": 0,
        "fabric_accuracy": 0,
        "overall_relevance": 0
    }
    
    # Renk doğruluğu
    color_keywords = ["beyaz", "siyah", "lacivert", "gri", "bej"]
    for pred, truth in zip(predictions, ground_truth):
        pred_colors = [c for c in color_keywords if c in pred.lower()]
        truth_colors = [c for c in color_keywords if c in truth.lower()]
        if pred_colors and truth_colors:
            metrics["color_accuracy"] += len(set(pred_colors) & set(truth_colors)) / len(set(truth_colors))
    
    metrics["color_accuracy"] /= len(predictions)
    
    return metrics

# Test set üzerinde değerlendirme
with open('test_results.json', 'r') as f:
    results = json.load(f)

predictions = [r['prediction'] for r in results]
ground_truth = [r['ground_truth'] for r in results]

metrics = calculate_metrics(predictions, ground_truth)
print(f"Metrics: {json.dumps(metrics, indent=2)}")
```

## 🔧 7. Sorun Giderme

### Out of Memory (OOM)

```bash
# Batch size'ı küçült
--per_device_train_batch_size 1

# Gradient accumulation artır
--gradient_accumulation_steps 16

# Gradient checkpointing aktif et
--gradient_checkpointing True

# DeepSpeed ZeRO-3 kullan
--deepspeed scripts/zero3.json
```

### Overfitting (Aşırı Öğrenme)

```bash
# Dropout artır
--lora_dropout 0.1

# Weight decay ekle
--weight_decay 0.01

# Erken durdurma
--evaluation_strategy "steps"
--eval_steps 250
--load_best_model_at_end True
```

### Yavaş Eğitim

```bash
# Mixed precision kullan
--bf16 True

# Flash Attention kullan
pip install flash-attn --no-build-isolation

# Daha fazla worker
--dataloader_num_workers 8
```

## 💡 8. İpuçları ve Best Practices

### Veri Seti
- ✅ Kalite > Miktar
- ✅ Çeşitli stil ve renkleri kapsayın
- ✅ Dengeli veri dağılımı
- ❌ Düşük kaliteli veya bulanık görseller

### Eğitim
- ✅ Küçük learning rate kullanın (1e-5 to 2e-5)
- ✅ Warmup steps ekleyin
- ✅ Checkpoint'leri düzenli kaydedin
- ❌ Çok fazla epoch kullanmayın (overfitting)

### Değerlendirme
- ✅ Validation set ayırın (%80 train, %20 val)
- ✅ Metriklerinizi takip edin
- ✅ Gerçek kullanıcılarla test edin
- ✅ A/B testing yapın

## 📚 9. Ek Kaynaklar

### Resmi Dokümantasyon
- [LLaVA GitHub](https://github.com/haotian-liu/LLaVA)
- [LLaVA Paper](https://arxiv.org/abs/2304.08485)
- [Vicuna Model](https://lmsys.org/blog/2023-03-30-vicuna/)

### Faydalı Tutorial'lar
- [Hugging Face Fine-tuning Guide](https://huggingface.co/docs/transformers/training)
- [DeepSpeed Tutorial](https://www.deepspeed.ai/tutorials/)
- [LoRA Paper](https://arxiv.org/abs/2106.09685)

### Veri Setleri
- [DeepFashion Dataset](http://mmlab.ie.cuhk.edu.hk/projects/DeepFashion.html)
- [Fashion-MNIST](https://github.com/zalandoresearch/fashion-mnist)
- [ModaNet](https://github.com/eBay/modanet)

## 🎯 10. Sonuç

Fine-tuning karmaşık bir süreçtir ancak doğru yapıldığında harika sonuçlar verir. 

**Başlamadan önce sorun:**
1. Yeterli verim var mı? (500+ etiketli görsel)
2. GPU kaynaklarım yeterli mi?
3. Süreç için zamanım var mı? (3-7 gün)
4. Modelfile + RAG yeterli değil mi?

Çoğu durumda **Modelfile + RAG** kombinasyonu yeterli olacaktır. Fine-tuning ancak çok spesifik ve büyük ölçekli projelerde gereklidir.

## 📞 Destek

Sorularınız için:
- LLaVA GitHub Issues
- Hugging Face Forums
- Reddit r/MachineLearning
- Discord: Hugging Face, EleutherAI

---

**İyi eğitimler! 🚀**

