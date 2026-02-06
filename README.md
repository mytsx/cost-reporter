# Cost Reporter

Python CLI aracı - İş akışı oturum loglarından maliyet raporları oluşturur.

## Özellikler

- JSON formatında token kullanım verilerini okur
- Kapsamlı özet rapor üretir:
  - Toplam maliyet
  - Node bazında maliyet
  - Model bazında maliyet
  - Sağlayıcı bazında maliyet
  - Çağrı başına ortalama token sayısı
- Hem formatlanmış konsol tablosu hem de JSON rapor dosyası çıktısı
- Komut satırı seçenekleri ile esnek kullanım

## Kurulum

```bash
# Sanal ortam oluştur
uv venv

# Bağımlılıkları yükle
uv add tabulate
```

## Kullanım

### Temel Kullanım

```bash
# Örnek veri ile rapor oluştur
uv run python cost_reporter.py sample_data.json

# Farklı çıktı dosyası belirt
uv run python cost_reporter.py logs.json -o my_report.json

# Sessiz mod (sadece JSON raporu oluştur)
uv run python cost_reporter.py logs.json --quiet
```

### Komut Satırı Seçenekleri

```
positional arguments:
  input_file            JSON log dosyasının yolu

options:
  -h, --help            Yardım mesajını göster
  -o OUTPUT, --output OUTPUT
                        JSON rapor dosyası adı (varsayılan: cost_report.json)
  -q, --quiet           Konsol çıktısını gizle, sadece JSON raporu oluştur
```

## Giriş Veri Formatı

JSON dosyası aşağıdaki alanlara sahip oturum log kayıtlarının bir listesini içermelidir:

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
  }
]
```

### Zorunlu Alanlar

- `node_id`: Node tanımlayıcısı
- `model_name`: Kullanılan model adı
- `input_tokens`: Giriş token sayısı
- `output_tokens`: Çıkış token sayısı
- `total_cost_usd`: USD cinsinden toplam maliyet
- `provider`: Sağlayıcı adı (örn: "anthropic", "openai")
- `timestamp`: ISO 8601 formatında zaman damgası

## Çıktı Formatı

### Konsol Tablosu

Araç dört tablo gösterir:

1. **Genel Özet**: Toplam maliyet, çağrı sayısı, token istatistikleri
2. **Node Bazında Maliyet**: Her node için maliyet dağılımı
3. **Model Bazında Maliyet**: Her model için maliyet dağılımı
4. **Sağlayıcı Bazında Maliyet**: Her sağlayıcı için maliyet dağılımı

### JSON Raporu

JSON raporu aşağıdaki yapıda tüm istatistikleri içerir:

```json
{
  "total_cost": 0.4535,
  "total_calls": 8,
  "total_input_tokens": 13800,
  "total_output_tokens": 7900,
  "avg_input_tokens": 1725.0,
  "avg_output_tokens": 987.5,
  "avg_cost_per_call": 0.0567,
  "cost_by_node": { ... },
  "cost_by_model": { ... },
  "cost_by_provider": { ... }
}
```

## Dosya Yapısı

```
cost_reporter/
├── cost_reporter.py      # Ana CLI modülü
├── report_formatter.py   # Rapor formatlama fonksiyonları
├── sample_data.json      # Örnek test verisi
└── README.md            # Bu dosya
```

## Modül Açıklaması

### cost_reporter.py

Ana CLI modülü, aşağıdaki fonksiyonları içerir:

- `load_session_logs()`: JSON dosyasından verileri yükler
- `calculate_summary()`: Özet istatistikleri hesaplar
- `main()`: CLI giriş noktası

### report_formatter.py

Rapor formatlama modülü, aşağıdaki fonksiyonları içerir:

- `format_console_table()`: Konsol tablosu formatlar
- `generate_json_report()`: JSON rapor dosyası oluşturur
- `format_currency()`: Para birimi formatlama yardımcı fonksiyonu
- `format_summary_for_json()`: JSON serileştirme için özet verilerini formatlar

## Örnek Çıktı

```
============================================================
COST REPORTER - SESSION SUMMARY
============================================================

+----------------------------+---------+
| Metric                     | Value   |
+============================+=========+
| Total Cost                 | $0.4535 |
+----------------------------+---------+
| Total Calls                | 8       |
+----------------------------+---------+
| Total Input Tokens         | 13,800  |
+----------------------------+---------+
| Total Output Tokens        | 7,900   |
+----------------------------+---------+
| Average Input Tokens/Call  | 1725.0  |
+----------------------------+---------+
| Average Output Tokens/Call | 987.5   |
+----------------------------+---------+
| Average Cost/Call          | $0.0567 |
+----------------------------+---------+
```

## Bağımlılıklar

- Python 3.8+
- tabulate: Tablo formatlama için

## Lisans

MIT License

## Katkıda Bulunma

Bu araç ChatDev sistemi ile entegre çalışacak şekilde tasarlanmıştır ve mevcut token tracking sisteminiz ile uyumludur.
