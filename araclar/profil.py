#!/usr/bin/env python3
"""Türkçe düz metnin üslup profilini çıkarır ve iki insan yazısı derlemiyle yan yana basar.

Kullanım:
    python3 araclar/profil.py taslak.txt
    python3 araclar/profil.py taslak.txt yayindaki.txt
    python3 araclar/profil.py kendi-derlemim/ taslak.txt

Dosya verilirse o dosya bir sütun olur. Klasör verilirse içindeki bütün .txt ve .md dosyaları
tek bir derlem sayılır ve tek sütun olur. Kendi türünüzden insan yazısı topladıysanız böyle ölçün.
Paragraflar boş satırla ayrılmış olmalı. Başlık, tablo ve kaynak listesi ölçümü bozar, gövde metnini verin.

Hazır iki sütun dil modellerinden önce yazılmış metinlerden hesaplandı:
    Sabah 2015     Sabah gazetesi, 2-8 Mart 2015, 28 yazardan 79 köşe yazısı (30.960 kelime, 3.018 cümle)
    Bilim Teknik   TÜBİTAK Bilim ve Teknik, Mart 2013, 2014 ve 2015 sayıları, 101 yazı (76.265 kelime, 4.915 cümle)
Bağlantılar kaynak/ klasöründe. Metinler telifli olduğu için depoda yok, yalnız bu toplu sayılar var.

Bu sayılar hedef olarak kullanılmaz. Bitmiş bir taslağın nereye düştüğünü görmek için bir kez bakılır.
Neden böyle olduğu belgeler/olcum.md içinde anlatılıyor. Cümle ayırma ve ek sınıflaması yaklaşık,
küçük farklar bir şey göstermez.
"""
import collections
import os
import re
import statistics as st
import sys

SABAH = {'ort cümle (kelime)': 10.6, 'ortanca cümle': 9, 'std/ort': 0.75, '% 5 kelime ve altı': 31, '% 25 kelime ve üstü': 6,
         '% 3+ kısa cümle dizisinde': 24, '% tek cümlelik paragraf': 53, 'bağlaç /1000': 18.0, 'birinci kişi /1000': 6.6,
         '; /1000': 1.6, ': /1000': 3.4, '... /1000': 8.9, '! /1000': 3.3, '( /1000': 2.6, '"değil," /1000': 0.7,
         '% cümle sonu -dı': 20, '% cümle sonu -yor': 13, '% cümle sonu -dır': 6, '% cümle sonu soru': 4, '% cümle sonu üç nokta': 9}
# Yazarlar arası aralık (700 kelimeden çok yazısı olan 21 yazar):
# ort cümle 7,1-21,0 | 5 kelime ve altı %8-%53 | üç nokta %0-%25 | birinci kişi 0-16/1000

BILIM_TEKNIK = {'ort cümle (kelime)': 15.7, 'ortanca cümle': 14, 'std/ort': 0.54, '% 5 kelime ve altı': 6, '% 25 kelime ve üstü': 13,
                '% 3+ kısa cümle dizisinde': 2, '% tek cümlelik paragraf': 20, 'bağlaç /1000': 14.9, 'birinci kişi /1000': 1.0,
                '; /1000': 0.3, ': /1000': 2.4, '... /1000': 0.1, '! /1000': 0.5, '( /1000': 5.1, '"değil," /1000': 0.2,
                '% cümle sonu -dı': 12, '% cümle sonu -yor': 27, '% cümle sonu -dır': 10, '% cümle sonu soru': 2, '% cümle sonu üç nokta': 0}
# Uzun yazılar arası aralık (700 kelimeden uzun 37 yazı):
# ort cümle 10,6-23,1 | std/ort 0,37-0,71 | 5 kelime ve altı %0-%12 | -yor ile biten %1-%71

KISALTMA = r'(?:Dr|Prof|Doç|Av|Op|Sn|St|vb|vs|bkz|No|Yrd|Alb|Gen|Org|Ltd|Şti|Mr|Mrs|Hz)\.'
BAGLAC = ['ama', 'fakat', 'ancak', 'çünkü', 'yani', 'zaten', 'oysa', 'üstelik', 'hatta', 'peki', 'tabii', 'belki', 'bence',
          'galiba', 'işte', 'hani', 'bile', 'yine', 'artık', 'ise', 'ayrıca', 'dolayısıyla', 'bu yüzden', 'o yüzden',
          'bu nedenle', 'öte yandan', 'bununla birlikte', 'sonuç olarak', 'kısacası', 'özetle']
BIRINCI_KISI = {'ben', 'bana', 'beni', 'benim', 'bende', 'benden', 'bence', 'biz', 'bize', 'bizi', 'bizim', 'bizde'}
KISA_CUMLE = 7  # "kısa cümle dizisi" için eşik: art arda en az üç cümle bu boyda ya da altında


def cumleler(metin):
    """Metni cümlelere böler. [1] gibi kaynak işaretleri atılır, kısaltmalardaki nokta cümle sonu sayılmaz."""
    t = re.sub(r'\[\d+\]', '', metin)
    t = re.sub(KISALTMA, lambda m: m.group(0).replace('.', '§'), t)
    parcalar = re.split(r'(?<=[.!?…])["”’\')]*\s+(?=["“‘\'(]*[A-ZÇĞİÖŞÜ0-9])', t)
    return [p.replace('§', '.').strip() for p in parcalar if re.search(r'\w', p)]


def son_ek(cumle):
    """Cümlenin nasıl bittiğini kabaca sınıflar: soru, üç nokta, -yor, -dır, -dı ya da başka."""
    s = cumle.rstrip(' "”’\')')
    if s.endswith('?'):
        return 'soru'
    if s.endswith('...') or s.endswith('…'):
        return 'üç nokta'
    kelimeler = re.sub(r'[\s"“”‘’\')\].,;:!?…]+$', '', cumle).split()
    son = kelimeler[-1].lower() if kelimeler else ''
    if re.search(r'yor(um|uz|sun|sunuz|lar|du|muş)?$', son):
        return '-yor'
    if re.search(r'(mış|miş|muş|müş|acak|ecek)', son):
        return 'başka'
    if re.search(r'(dır|dir|dur|dür|tır|tir|tur|tür)(lar|ler)?$', son):
        return '-dır'
    if re.search(r'(dı|di|du|dü|tı|ti|tu|tü)(m|n|k|lar|ler|nız|niz)?$', son):
        return '-dı'
    return 'başka'


def profil(paragraflar):
    metin = ' '.join(paragraflar)
    kelimeler = [w.lower() for w in re.findall(r"[^\W\d_]+(?:['’][^\W\d_]+)?", metin)]
    n = len(kelimeler)
    duz = ' ' + ' '.join(kelimeler) + ' '
    binde = lambda adet: round(1000 * adet / n, 1)

    cumle_listesi = [c for p in paragraflar for c in cumleler(p)]
    boylar = [len(c.split()) for c in cumle_listesi]
    if not boylar:
        raise ValueError('metinde cümle bulunamadı')
    yuzde = lambda adet: round(100 * adet / len(boylar))

    dizi = dizide = 0
    for boy in boylar + [99]:
        if boy <= KISA_CUMLE:
            dizi += 1
        else:
            if dizi >= 3:
                dizide += dizi
            dizi = 0

    sonlar = collections.Counter(son_ek(c) for c in cumle_listesi)
    paragraf_cumle = [len(cumleler(p)) for p in paragraflar]

    return {
        'kelime': n,
        'ort cümle (kelime)': round(st.mean(boylar), 1),
        'ortanca cümle': st.median(boylar),
        'std/ort': round(st.pstdev(boylar) / st.mean(boylar), 2),
        '% 5 kelime ve altı': yuzde(sum(b <= 5 for b in boylar)),
        '% 25 kelime ve üstü': yuzde(sum(b >= 25 for b in boylar)),
        '% 3+ kısa cümle dizisinde': yuzde(dizide),
        '% tek cümlelik paragraf': round(100 * sum(c == 1 for c in paragraf_cumle) / len(paragraf_cumle)),
        'bağlaç /1000': binde(sum(duz.count(' ' + b + ' ') for b in BAGLAC)),
        'birinci kişi /1000': binde(sum(k in BIRINCI_KISI for k in kelimeler)),
        '; /1000': binde(metin.count(';')),
        ': /1000': binde(metin.count(':')),
        '... /1000': binde(metin.count('...')),
        '! /1000': binde(metin.count('!')),
        '( /1000': binde(metin.count('(')),
        '"değil," /1000': binde(metin.count(' değil,')),
        '% cümle sonu -dı': yuzde(sonlar['-dı']),
        '% cümle sonu -yor': yuzde(sonlar['-yor']),
        '% cümle sonu -dır': yuzde(sonlar['-dır']),
        '% cümle sonu soru': yuzde(sonlar['soru']),
        '% cümle sonu üç nokta': yuzde(sonlar['üç nokta']),
    }


def paragraf_oku(yol):
    with open(yol, encoding='utf-8') as f:
        return [p.strip() for p in f.read().split('\n\n') if p.strip()]


def sutun(yol):
    """Bir dosyayı ya da bir klasördeki bütün .txt ve .md dosyalarını tek sütun olarak okur."""
    if os.path.isdir(yol):
        dosyalar = sorted(os.path.join(kok, ad) for kok, _, adlar in os.walk(yol)
                          for ad in adlar if ad.lower().endswith(('.txt', '.md')))
        if not dosyalar:
            sys.exit(f'{yol}: klasörde .txt ya da .md dosyası yok')
        ad = f'{os.path.basename(os.path.normpath(yol))} ({len(dosyalar)})'
        return ad, [p for d in dosyalar for p in paragraf_oku(d)]
    return os.path.basename(yol), paragraf_oku(yol)


if __name__ == '__main__':
    yollar = sys.argv[1:]
    if not yollar or yollar[0] in ('-h', '--help'):
        sys.exit(__doc__)
    sutunlar = []
    for yol in yollar:
        if not os.path.exists(yol):
            sys.exit(f'{yol}: bulunamadı')
        ad, paragraflar = sutun(yol)
        try:
            sutunlar.append((ad[:18], profil(paragraflar)))
        except ValueError as hata:
            sys.exit(f'{yol}: {hata}')
    print(f"{'ölçü':30s} {'Sabah 2015':>11s} {'Bilim Teknik':>13s} " + ' '.join(f'{ad:>18s}' for ad, _ in sutunlar))
    for olcu in sutunlar[0][1]:
        print(f"{olcu:30s} {str(SABAH.get(olcu, '')):>11s} {str(BILIM_TEKNIK.get(olcu, '')):>13s} "
              + ' '.join(f'{str(p[olcu]):>18s}' for _, p in sutunlar))
