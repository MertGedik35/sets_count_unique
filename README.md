# sets_count_unique

Basit bir Python betiği: verilen listenin **benzersiz (unique)** elemanlarını bulur ve
kaç farklı değer olduğunu ekrana yazdırır. Bu proje `set` (küme) yapısını,
`len()` ve `sorted()` kullanımını pekiştirmek içindir.

## Neler Öğrenirsin?
- `set` ile tekrarlı elemanları tekilleştirmek
- `len(set(...))` ile benzersiz eleman sayısını bulmak
- `sorted(...)` ile sırasız set öğelerini okunaklı şekilde listelemek
- Küçük bir scripti Git/GitHub ile versiyonlamak

## Gereksinimler
- Python 3.8+ (öneri: 3.12+)
- Terminal/PowerShell

## Kullanım
Depoyu klonlayıp dizine geçin ve çalıştırın:

```bash
git clone https://github.com/MertGedik35/sets_count_unique.git
cd sets_count_unique
python sets_count_unique.py
Örnek Çıktı
text
Kodu kopyala
Mevcut liste şu şekilde: [1, 1, 2, 2, 2, 3, 5, 5, 8, 8, 13, 13, 13]
Mevcut listede 6 tane farklı değer var ve şunlardır: [1, 2, 3, 5, 8, 13]
Not: Set’ler sırasızdır. Bu nedenle ekranda sıralı görmek için sorted(unique) kullanılır.

Dosya Yapısı (öneri)
Kodu kopyala
sets_count_unique/
  sets_count_unique.py
  README.md
Geliştirme Fikirleri (Opsiyonel)
Listeyi kod içine yazmak yerine numbers.txt dosyasından oku

Komut satırı argümanı ile liste almak (ör. python sets_count_unique.py 1,1,2,3,5)

Tekilleştirilmiş listeyi unique.txt dosyasına yazdırmak

Basit bir test eklemek (unittest)

Git Hızlı Komutları
bash
Kodu kopyala
git add .
git commit -m "Add README for sets_count_unique"
git push
sql
Kodu kopyala

Kaydedince şu komutlarla gönder:

```powershell
git add README.md
git commit -m "Add README for sets_count_unique"
git push
