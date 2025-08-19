# WebScraper

Basit bir Tkinter arayüzüyle Trendyol, Amazon ve Hepsiburada'da ürün araması yapan masaüstü uygulaması.

## Özellikler
- Tek site veya Tümü seçeneğiyle arama
- Ürün adıyla arama
- Sonuçları Treeview içinde site başlıkları altında iki sütun (Ürün, Fiyat) halinde gösterme
- Her siteden en fazla 10 ürün gösterimi

## Gereksinimler
- Python 3.11+
- Google Chrome ve uyumlu ChromeDriver
- Selenium
- Tkinter (bazı sistemlerde ayrıca kurulması gerekebilir)

## Kurulum
Proje dizininde:
```bash
pip install selenium
# ChromeDriver'ı indirin ve PATH'e ekleyin veya scrapers içindeki webdriver çağrısını uygun şekilde ayarlayın
```

## Çalıştırma
```bash
python main.py
```

## Kullanım
- Arama kutusuna ürün adını yazın.
- Site seçin (veya Tümü).
- "Ara" butonuna basın — sonuçlar site başlıkları altında ürün ve fiyat sütunlarıyla listelenecek.

## Notlar
- Scraper'lar sitelerin HTML yapısına bağlıdır; site değişikliklerinde güncelleme gerekebilir.
- İnternet hızına göre sayfa yükleme gecikmeleri olabilir.
- Aşırı istekten kaçınmak için sonuçlar 10 ürünle sınırlandırıldı.