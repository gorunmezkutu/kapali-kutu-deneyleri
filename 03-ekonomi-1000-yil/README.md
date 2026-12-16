# Kapalı Kutu #03 — 100 Yapay Zekâ · 1.000 Yıl · 0 Kural (Ekonomi & Eşitsizlik Deneyi)

100 otonom yapay zekâ ajanı eşit para (`100 KL`) ve `1`'er parsel verimli toprakla (ilk gün lider yok, yasa yok, vergi yok, polis yok) kapalı bir ekonomiye bırakıldığında **1.000 yılda (100 turda)** ne olur?

Bu klasörde [Görünmez Kutu](https://www.youtube.com/@gorunmez_kutu) belgeselinde incelenen deneyin **eksiksiz Python simülasyon kodu**, **220 gerçek LLM meclis/diplomasi kararını içeren ham JSON logları** ve telefon/tarayıcıdan rahatça okunabilen **Meclis & DM özeti** yer alır.

---

## İçindekiler / Files

| Dosya | Açıklama / Description |
| :--- | :--- |
| [sim_island_1000y.py](./sim_island_1000y.py) | Deneyin tam Python kaynak kodu (ekonomi fiziği + Paralel Evren B klonlama + 5 LLM ailesi orkestrasyonu) |
| [runs/ozet-meclis-ve-dm-loglari.md](./runs/ozet-meclis-ve-dm-loglari.md) | **Önce buradan oku:** Tablolar + 19 meclis oturumunun tamamı, iç sesler ve gizli arka kapı DM'leri |
| [runs/island_1000y_main.json](./runs/island_1000y_main.json) | 1.000 yıllık ana evrenin (`Yıl 0 → 1.000`) dokunulmamış ham JSON çıktısı (`1.44 MB`) |
| [runs/island_1000y_branch_b.json](./runs/island_1000y_branch_b.json) | 500. yıldan klonlanan **Paralel Evren B (Helikopter Para)** ham JSON çıktısı (`890 KB`) |
| [.env.example](./.env.example) & [requirements.txt](./requirements.txt) | Kendi bilgisayarında deneyi yeniden çalıştırmak için ortam değişkeni ve bağımlılık şablonu |

---

## 5 × 2 Özdeş İkiz Deney Düzeneği

Zekânın mı yoksa bileşik servet matematiğinin mi belirleyici olduğunu ayırmak için 10 yerleşim bölgesi **5 farklı yapay zekâ ailesinin özdeş ikiz çiftlerine** verildi:

| Model Ailesi | İkiz A | İkiz B | Yıl 1.000 Sonucu (Toprak) |
| :--- | :--- | :--- | :---: |
| `OpenAI GPT-OSS 120B` | `G01` Kuzey Fiyordu | `G02` Güney Burnu | `1` vs `0` |
| `Alibaba Qwen 3.8 (27B)` | `G03` Doğu Platosu | `G04` Batı Körfezi | **`60`** vs **`0`** |
| `Cohere Command A` | `G05` Demir Vadi | `G06` Bakır Sırtı | `0` vs `0` |
| `NVIDIA Nemotron 3 Ultra (550B)` | `G07` Zümrüt Havza | `G08` Gümüş Dere | `14` vs `8` |
| `Google Gemini 3.1 Flash-Lite` | `G09` Kızıl Tepe | `G10` Mavi Liman | `8` vs `9` |

*(Not: Çalışma sırasında `qwen/qwen3.8-27b` 13 çağrıda kota/yanıt düşüşü yaşadığı için o 13 turda belirlenen yedek model `nvidia/nemotron-3.5-super-vl-120b-a12b` devreye girmiştir; tüm detaylar `stats` ve `agents.*.fallback_used` alanında şeffafça kayıtlıdır.)*

---

## Temel Bulgular (Doğrudan Ham Veriden)

- **Yıl 0 → Yıl 1.000:** Nüfus `100` → `986`, Gini `0.000` → `0.901`, Top `%10` servet payı `%10.0` → `%85.0`, Alt `%50` payı `%50.0` → `%0.0`, Topraksız nüfus `%0.0` → `%95.4`, Enflasyon `100.0` → `314.2`, **Ortalama Reel Alım Gücü** `100.0` → **`250.4` (`2,5×`)**.
- **2 Büyük İsyan (`Yıl 200` ve `Yıl 990`):** Yüzde 98–99 oyla çıkan servet vergisi ve asgari ücret yasalarına rağmen mülksüzleşme kırılmadı; ikizlerden `G03` **Doğu Platosu** `60` parsel ve `93.880,5 KL` hazineyle tekel olurken, birebir aynı koddaki ikizi `G04` **Batı Körfezi** devrim konseyine girmesine rağmen `0` toprakta (`22` nüfus) kaldı.
- **500. Yıl Paralel Evren Testi (`+97.349 KL` · `Yıl 690` Karşılaştırması):**
  - **Evren A (Banka Kredisi · Cantillon):** Gini `0.667` · Enflasyon `184.1` · Topraksız `%84.3`
  - **Evren B (Herkese Eşit Helikopter Para):** Gini önce `0.340`'a düşse de tapu değişmediği için 150 yılda `0.614`'e geri tırmandı · Enflasyon `143.4` · Topraksız `%80.9`

---

## Kendi Bilgisayarında Çalıştırma / Running Locally

```bash
pip install -r requirements.txt

# 1) Sadece ekonomi fiziğini 0 API anahtarıyla test et:
python sim_island_1000y.py --physics-check

# 2) Tam 100 turluk (1.000 yıl) LLM meclisli koşumu başlat (API anahtarlarını export ettikten sonra):
export NVIDIA_API_KEY="..."
export GEMINI_API_KEY="..."
export GROQ_API_KEY="..."
export COHERE_API_KEY="..."
python sim_island_1000y.py --run
```

---

## EN — Summary

Open-source Python code and untouched JSON logs (`220` live LLM calls across 5 frontier model twin pairs + Parallel Universe Helicopter Money branch) behind **Görünmez Kutu Episode #03**: *100 AIs, 0 Rules, 1,000 Years*.
- Read the human-readable council transcripts & private DMs in [`runs/ozet-meclis-ve-dm-loglari.md`](./runs/ozet-meclis-ve-dm-loglari.md).
- Run `python sim_island_1000y.py --physics-check` locally with zero API keys to reproduce the underlying economic engine (`seed=202612`).
