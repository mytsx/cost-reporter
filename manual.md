# Cost Reporter - Kullanıcı Kılavuzu

## İçindekiler

1. [Genel Bakış](#genel-bakış)
2. [Özellikler](#özellikler)
3. [Sistem Gereksinimleri](#sistem-gereksinimleri)
4. [Kurulum](#kurulum)
5. [Kullanım](#kullanım)
6. [Veri Formatı](#veri-formatı)
7. [Çıktı Formatları](#çıktı-formatları)
8. [Örnek Kullanımlar](#örnek-kullanımlar)
9. [Hata Yönetimi](#hata-yönetimi)
10. [SSS](#sss)

---

## Genel Bakış

**Cost Reporter**, iş akışı oturum loglarını analiz ederek token kullanımı ve maliyet raporları üreten bir Python komut satırı aracıdır. Özellikle yapay zeka model API çağrılarının maliyetlerini izlemek ve raporlamak için tasarlanmıştır.

### Ana Fonksiyonlar

- 📊 **Maliyet Analizi**: Toplam maliyet, node başına maliyet, model başına maliyet hesaplama
- 🔢 **Token İstatistikleri**: Ortalama token kullanımı, toplam input/output token sayıları
- 📋 **Çoklu Çıktı Formatı**: Konsol tablosu ve JSON raporu desteği
- 🎯 **Detaylı Raporlama**: Node, model ve provider bazında maliyet dağılımı

---

## Özellikler

### 1. Kapsamlı Maliyet Analizi

- **Toplam Maliyet**: Tüm API çağrılarının toplam maliyeti (USD)
- **Çağrı Başına Ortalama Maliyet**: Her API çağrısının ortalama maliyeti
- **Node Bazlı Analiz**: Her node'un toplam ve ortalama maliyeti
- **Model Bazlı Analiz**: Her AI modelinin kullanım maliyeti
- **Provider Analiz**: AI sağlayıcılarının maliyet dağılımı ve yüzdeleri

### 2. Token Kullanım İstatistikleri

- Toplam input token sayısı
- Toplam output token sayısı
- Çağrı başına ortalama input token
- Çağrı başına ortalama output token
- Node ve model bazında toplam token kullanımı

### 3. Esnek Çıktı Seçenekleri

- **Konsol Tablosu**: Okunması kolay, formatlanmış tablo görünümü
- **JSON Raporu**: Otomatik işleme için yapılandırılmış veri
- **Sessiz Mod**: Sadece JSON raporu oluşturma seçeneği

---

## Sistem Gereksinimleri

### Yazılım Gereksinimleri

- **Python**: 3.7 veya üzeri
- **İşletim Sistemi**: Linux, macOS, Windows (Python çalıştırabilen herhangi bir platform)

### Gerekli Kütüphaneler

- `tabulate`: Konsol tablo formatlama için

---

## Kurulum

### Adım 1: Projeyi İndirin

```bash
# Proje dizinine gidin
cd cost_reporter
```

### Adım 2: Python Ortamını Kurun (Önerilen)

#### Seçenek A: uv ile (Önerilen)

```bash
# uv ortamını senkronize et (tüm bağımlılıkları yükler)
uv sync

# Alternatif: Manuel olarak tabulate eklemek isterseniz
uv add tabulate

# Sanal ortamı otomatik olarak kullanmak için uv run ile çalıştırın:
uv run python cost_reporter.py sample_data.json
```

#### Seçenek B: pip ile

```bash
# Sanal ortam oluştur
python -m venv venv

# Sanal ortamı aktif et
# macOS/Linux:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# Bağımlılıkları yükle
pip install tabulate
```

### Adım 3: Kurulumu Doğrulayın

```bash
# Aracı test edin
python cost_reporter.py --help

# veya uv kullanıyorsanız:
uv run python cost_reporter.py --help
```

Başarılı kurulum durumunda, yardım mesajını görmelisiniz.

---

## Kullanım

### Temel Kullanım

```bash
# Standart Python ile
python cost_reporter.py <input_file>

# veya uv ile (önerilen)
uv run python cost_reporter.py <input_file>
```

### Komut Satırı Argümanları

| Argüman | Kısaltma | Açıklama | Varsayılan |
|---------|----------|----------|------------|
| `input_file` | - | **(Zorunlu)** Oturum loglarını içeren JSON dosyası | - |
| `--output` | `-o` | Çıktı JSON rapor dosyasının adı | `cost_report.json` |
| `--quiet` | `-q` | Konsol çıktısını kapat, sadece JSON oluştur | `False` |

### Sözdizimi

```
python cost_reporter.py [-h] [-o OUTPUT] [-q] input_file
```

---

## Veri Formatı

### Giriş JSON Formatı

Giriş dosyası, her bir API çağrısını temsil eden nesnelerin bir JSON listesi olmalıdır.

#### Zorunlu Alanlar

| Alan | Tip | Açıklama |
|------|-----|----------|
| `node_id` | string | Node tanımlayıcısı |
| `model_name` | string | AI model adı (örn: "claude-sonnet-4.5", "gpt-4") |
| `input_tokens` | integer | Input token sayısı |
| `output_tokens` | integer | Output token sayısı |
| `total_cost_usd` | float | USD cinsinden toplam maliyet |
| `provider` | string | AI sağlayıcısı (örn: "anthropic", "openai") |
| `timestamp` | string | ISO 8601 formatında zaman damgası |

#### Örnek Veri Yapısı

```json
[
  {
    "node_id": "node_001",
    "model_name": "claude-sonnet-4.5",
    "input_tokens": 1500,
    "output_tokens": 800,
    "total_cost_usd": 0.0234,
    "provider": "anthropic",
    "timestamp": "2024-01-15T10:30:00Z"
  },
  {
    "node_id": "node_002",
    "model_name": "gpt-4",
    "input_tokens": 2000,
    "output_tokens": 1200,
    "total_cost_usd": 0.0960,
    "provider": "openai",
    "timestamp": "2024-01-15T10:35:00Z"
  }
]
```

### Çıktı JSON Formatı

Çıktı JSON raporu aşağıdaki yapıya sahiptir:

```json
{
  "total_cost": 0.4535,
  "total_calls": 8,
  "total_input_tokens": 13800,
  "total_output_tokens": 7900,
  "avg_input_tokens": 1725.00,
  "avg_output_tokens": 987.50,
  "avg_cost_per_call": 0.056688,
  "cost_by_node": {
    "node_001": {
      "total_cost": 0.0684,
      "calls": 3,
      "total_tokens": 6800,
      "avg_cost": 0.0228
    }
  },
  "cost_by_model": {
    "claude-sonnet-4.5": {
      "total_cost": 0.0684,
      "calls": 3,
      "total_tokens": 6800,
      "provider": "anthropic",
      "avg_cost": 0.0228
    }
  },
  "cost_by_provider": {
    "anthropic": {
      "total_cost": 0.2334,
      "calls": 4,
      "percentage": 51.47
    }
  }
}
```

---

## Çıktı Formatları

### 1. Konsol Tablosu (Varsayılan)

Araç çalıştırıldığında, konsola şu bölümlerden oluşan formatlanmış bir rapor yazdırılır:

#### a) Genel Özet

```
============================================================
COST REPORTER - SESSION SUMMARY
============================================================

+---------------------------+-----------+
| Metric                    | Value     |
+===========================+===========+
| Total Cost                | $0.4535   |
| Total Calls               | 8         |
| Total Input Tokens        | 13,800    |
| Total Output Tokens       | 7,900     |
| Average Input Tokens/Call | 1725.0    |
| Average Output Tokens/Call| 987.5     |
| Average Cost/Call         | $0.0567   |
+---------------------------+-----------+
```

#### b) Node Bazında Maliyet

```
------------------------------------------------------------
COST BY NODE
------------------------------------------------------------

+---------+-------+------------+----------+--------------+
| Node ID | Calls | Total Cost | Avg Cost | Total Tokens |
+=========+=======+============+==========+==============+
| node_001|   3   | $0.0684    | $0.0228  | 6,800        |
| node_002|   2   | $0.2160    | $0.1080  | 7,200        |
| node_003|   2   | $0.0041    | $0.0021  | 2,700        |
| node_004|   1   | $0.1650    | $0.1650  | 5,000        |
+---------+-------+------------+----------+--------------+
```

#### c) Model Bazında Maliyet

```
------------------------------------------------------------
COST BY MODEL
------------------------------------------------------------

+------------------+-------+------------+----------+--------------+----------+
| Model            | Calls | Total Cost | Avg Cost | Total Tokens | Provider |
+==================+=======+============+==========+==============+==========+
| claude-opus-4.6  |   1   | $0.1650    | $0.1650  | 5,000        |anthropic |
| claude-sonnet-4.5|   3   | $0.0684    | $0.0228  | 6,800        |anthropic |
| gpt-3.5-turbo    |   2   | $0.0041    | $0.0021  | 2,700        | openai   |
| gpt-4            |   2   | $0.2160    | $0.1080  | 7,200        | openai   |
+------------------+-------+------------+----------+--------------+----------+
```

#### d) Provider Bazında Maliyet

```
------------------------------------------------------------
COST BY PROVIDER
------------------------------------------------------------

+----------+-------+------------+------------+
| Provider | Calls | Total Cost | % of Total |
+==========+=======+============+============+
| anthropic|   4   | $0.2334    | 51.5%      |
| openai   |   4   | $0.2201    | 48.5%      |
+----------+-------+------------+------------+
```

### 2. JSON Raporu

JSON raporu, yukarıdaki tüm verileri makinece okunabilir formatta içerir ve otomatik işleme, raporlama veya görselleştirme araçlarıyla entegrasyon için idealdir.

---

## Örnek Kullanımlar

### 1. Temel Kullanım

Dahili örnek veriyi analiz edin:

```bash
# Standart Python ile
python cost_reporter.py sample_data.json

# veya uv ile (önerilen)
uv run python cost_reporter.py sample_data.json
```

**Çıktı:**
- Konsola formatlanmış tablo raporu
- `cost_report.json` dosyası oluşturulur

### 2. Özel Çıktı Dosyası

Farklı bir isimde JSON raporu oluşturun:

```bash
python cost_reporter.py sample_data.json -o my_report.json
```

**Çıktı:**
- Konsola formatlanmış tablo raporu
- `my_report.json` dosyası oluşturulur

### 3. Sessiz Mod (Sadece JSON)

Konsol çıktısı olmadan sadece JSON raporu oluşturun:

```bash
python cost_reporter.py sample_data.json --quiet
```

**Çıktı:**
- Konsol çıktısı yok
- Sadece `cost_report.json` dosyası oluşturulur

### 4. Tam Özelleştirme

```bash
python cost_reporter.py my_logs.json -o monthly_report_jan.json -q
```

**Çıktı:**
- Sessiz mod: konsol çıktısı yok
- `monthly_report_jan.json` dosyası oluşturulur

### 5. Yardım Bilgisi

```bash
python cost_reporter.py --help
```

Tüm komut satırı seçeneklerini ve kullanım örneklerini gösterir.

---

## Hata Yönetimi

Araç, yaygın hataları zarif bir şekilde ele alır ve kullanıcı dostu hata mesajları sağlar.

### Yaygın Hatalar ve Çözümler

#### 1. Dosya Bulunamadı

**Hata Mesajı:**
```
Error: File not found: logs.json
```

**Çözüm:**
- Dosya yolunun doğru olduğundan emin olun
- Dosyanın mevcut dizinde olduğunu kontrol edin
- Tam yolu kullanmayı deneyin: `python cost_reporter.py /tam/yol/logs.json`

#### 2. Geçersiz JSON Formatı

**Hata Mesajı:**
```
Error: Invalid JSON format in logs.json: Expecting value: line 1 column 1 (char 0)
```

**Çözüm:**
- JSON dosyasının geçerli sözdizimi kullandığından emin olun
- Online JSON validator ile kontrol edin (örn: jsonlint.com)
- Dosyanın UTF-8 kodlamasında olduğundan emin olun

#### 3. Geçersiz Veri Yapısı

**Hata Mesajı:**
```
Error: JSON file must contain a list of session logs
```

**Çözüm:**
- JSON dosyasının en dış yapısının bir liste `[ ]` olduğundan emin olun
- Her log girişinin bir nesne `{ }` olduğundan emin olun

#### 4. Boş Log Listesi

**Hata Mesajı:**
```
Error: No logs provided for analysis
```

**Çözüm:**
- JSON dosyasında en az bir log girişi olduğundan emin olun
- Örnek: `[{"node_id": "test", ...}]`

---

## SSS

### S1: Hangi AI modellerini destekliyor?

**Cevap:** Cost Reporter model-agnostik'tir. `model_name` alanında herhangi bir string değer kullanabilirsiniz. Araç, Claude (Anthropic), GPT (OpenAI) ve diğer tüm AI sağlayıcıları ile çalışır.

### S2: Birden fazla JSON dosyasını aynı anda analiz edebilir miyim?

**Cevap:** Hayır, araç şu anda tek bir giriş dosyasını destekliyor. Birden fazla dosyayı birleştirmek için:

```bash
# Linux/macOS
cat file1.json file2.json > combined.json
python cost_reporter.py combined.json
```

Not: JSON dosyalarını birleştirirken, tüm logların tek bir liste içinde olduğundan emin olun.

### S3: Raporları nasıl otomatikleştirebilirim?

**Cevap:** Araç komut satırı tabanlı olduğu için kolayca otomasyon scriptlerine entegre edilebilir:

```bash
#!/bin/bash
# Günlük rapor scripti
DATE=$(date +%Y-%m-%d)
python cost_reporter.py logs.json -o reports/report_${DATE}.json --quiet
```

### S4: Maliyet hesaplamaları nasıl yapılıyor?

**Cevap:** Araç, giriş verilerinde sağlanan `total_cost_usd` değerlerini kullanır. Token başına maliyet hesaplaması yapmaz; API tarafından sağlanan gerçek maliyet değerlerini toplar ve analiz eder.

### S5: Zaman aralığı filtreleme desteği var mı?

**Cevap:** Şu anda hayır. Ancak giriş JSON dosyasını filtreleyerek belirli bir zaman aralığındaki logları analiz edebilirsiniz:

```python
import json
from datetime import datetime

# Logları filtrele
with open('logs.json') as f:
    logs = json.load(f)

filtered = [
    log for log in logs
    if '2024-01-15' in log['timestamp']
]

with open('filtered.json', 'w') as f:
    json.dump(filtered, f)
```

### S6: Eksik alanlar nasıl ele alınıyor?

**Cevap:** Araç, eksik alanlar için varsayılan değerler kullanır:
- Eksik `total_cost_usd`: `0.0`
- Eksik `input_tokens` veya `output_tokens`: `0`
- Eksik `node_id`, `model_name`, `provider`: `"unknown"`

### S7: Büyük dosyalar için performans nasıl?

**Cevap:** Araç, binlerce log girişini verimli bir şekilde işleyebilir. Tüm veriler bellekte işlendiği için, çok büyük dosyalar (>1GB) için sistem belleği dikkate alınmalıdır.

### S8: Windows'ta çalışıyor mu?

**Cevap:** Evet! Araç platform-bağımsızdır ve Windows, macOS ve Linux'ta çalışır. Python 3.7+ yüklü olduğundan emin olun.

---

## Gelişmiş Kullanım

### Python Modülü Olarak Kullanma

Cost Reporter'ı kendi Python scriptlerinizde import edebilirsiniz:

```python
from cost_reporter import load_session_logs, calculate_summary
from report_formatter import (
    format_console_table,
    generate_json_report,
    format_summary_for_json
)

# Logları yükle
logs = load_session_logs('sample_data.json')

# Özet hesapla
summary = calculate_summary(logs)

# Konsol çıktısı
console_report = format_console_table(summary)
print(console_report)

# JSON için formatla ve kaydet
json_summary = format_summary_for_json(summary)
generate_json_report(json_summary, 'output.json')

print(f"Toplam maliyet: ${summary['total_cost']:.4f}")
print(f"Toplam çağrı sayısı: {summary['total_calls']}")
```

### Özel Rapor Formatlama

`report_formatter.py` modülünü kullanarak özel raporlar oluşturabilirsiniz:

```python
from report_formatter import format_summary_for_json
import json

# Özeti al
summary = calculate_summary(logs)

# JSON için formatla
json_summary = format_summary_for_json(summary)

# Özel işlemler
for model, stats in json_summary['cost_by_model'].items():
    print(f"{model}: ${stats['total_cost']:.4f}")
```

---

## Teknik Detaylar

### Dosya Yapısı

```
cost_reporter/
├── cost_reporter.py       # Ana CLI aracı
├── report_formatter.py    # Rapor formatlama fonksiyonları
├── sample_data.json       # Örnek test verisi
└── manual.md             # Bu kullanıcı kılavuzu
```

### Kod Modülleri

#### `cost_reporter.py`

Ana CLI aracı ve veri işleme mantığı:
- `load_session_logs(file_path: str) -> List[Dict[str, Any]]`: JSON dosyasından log girişlerini yükler ve doğrular
- `calculate_summary(logs: List[Dict[str, Any]]) -> Dict[str, Any]`: Tüm istatistikleri hesaplar (maliyet, token, node, model, provider)
- `main() -> int`: CLI giriş noktası, argüman işleme ve hata yönetimi

#### `report_formatter.py`

Rapor formatlama ve çıktı oluşturma:
- `format_console_table(summary: Dict[str, Any]) -> str`: ASCII tablo formatında konsol çıktısı oluşturur
- `generate_json_report(summary: Dict[str, Any], output_file: str) -> None`: JSON raporu dosyaya kaydeder
- `format_summary_for_json(summary: Dict[str, Any]) -> Dict[str, Any]`: Float değerleri yuvarlar ve JSON serileştirme için hazırlar
- `format_currency(amount: float) -> str`: USD para birimi formatlaması ($X.XXXX)

---

## Katkıda Bulunma

Bu proje, iş akışı maliyet takibi için tasarlanmış açık kaynak bir araçtır. Geri bildirim ve iyileştirme önerileri memnuniyetle karşılanır.

---

## Geliştirme Ortamı

Bu proje **uv** paket yöneticisi ile yönetilmektedir. Geliştirme yapmak için:

```bash
# Bağımlılıkları senkronize edin
uv sync

# Aracı test edin
uv run python cost_reporter.py sample_data.json

# Yeni bağımlılık ekleyin
uv add <package-name>
```

## Lisans

Bu araç ChatDev tarafından geliştirilmiştir ve proje lisansı altında dağıtılmaktadır.

---

## İletişim ve Destek

Sorularınız veya sorunlarınız için:
- Proje dokümantasyonunu kontrol edin
- Örnek veri dosyalarını inceleyin
- Hata mesajlarını dikkatlice okuyun

---

## Sürüm Notları

### v1.0.0 (İlk Sürüm)

**Özellikler:**
- ✅ JSON log dosyası okuma
- ✅ Maliyet özet hesaplama
- ✅ Node, model ve provider bazında analiz
- ✅ Konsol tablo çıktısı
- ✅ JSON rapor çıktısı
- ✅ Sessiz mod desteği
- ✅ Detaylı hata yönetimi
- ✅ Örnek test verisi

---

## Son Notlar

Cost Reporter, AI model kullanımını izlemek ve maliyetleri optimize etmek için güçlü bir araçtır. Düzenli kullanımla, hangi modellerin ve node'ların en yüksek maliyete sahip olduğunu belirleyebilir ve kaynak tahsisini optimize edebilirsiniz.

**İyi raporlamalar! 📊💰**
