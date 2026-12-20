# Ölçüm

Üç yeniden yazımdan sonra elimizde "insan gibi" diye bir hedef vardı ama neye benzediğini gösteren bir şey yoktu. Çalışmanın sahibi önce 2015'ten bir gazetenin bir haftalık köşe yazılarının, sonra 2013-2015 arasındaki bilim dergilerinin okunmasını istedi. Hepsi dil modellerinden önce yazılmış metinler.

## Derlemler

| Derlem | Kapsam | Kelime |
|---|---|---|
| Sabah gazetesi, 2-8 Mart 2015 | 28 yazardan 79 köşe yazısı | 30.960 |
| Milliyet, Abbas Güçlü, aynı hafta | 6 eğitim yazısı | 2.684 |
| TÜBİTAK Bilim ve Teknik, Mart 2013, Mart 2014, Mart 2015 | 101 yazı, 37'si 700 kelimeden uzun | 76.265 |

Sabah örneği ağırlıkla siyaset yazısıydı. Güçlü'nün yazıları, konusu rehbere en yakın köşe olduğu için eklendi. Bilim ve Teknik ise kurum sesiyle yazılan, kaynak gösteren açıklama yazısı olduğu için seçildi.

Yazıların metinleri telifli olduğu için depoda yalnız bağlantıları ([kaynak/](../kaynak/)) ve aşağıdaki toplu sayılar var. İndirilen dosyalar ölçümden sonra silindi.

## Tablo

| Ölçü | Sabah 2015 | Güçlü 2015 | Bilim ve Teknik 2013-15 | Yayındaki rehber | İkinci yeniden yazım | Dördüncü yeniden yazım |
|---|---|---|---|---|---|---|
| Ortalama cümle (kelime) | 10,6 | 10,1 | 15,7 | 12,8 | 12,7 | 14,0 |
| Cümle boyu yayılımı (std/ort) | 0,75 | 0,68 | 0,54 | 0,53 | 0,47 | 0,48 |
| 5 kelime ve altı cümle | %31 | %27 | %6 | %15 | %9 | %10 |
| 25 kelime ve üstü cümle | %6 | %4 | %13 | %6 | %5 | %7 |
| 3+ kısa cümlelik dizide olan | %24 | %24 | %2 | %3 | %6 | %3 |
| Tek cümlelik paragraf | %53 | %68 | %20 | %44 | %24 | %15 |
| Paragraf boyu (ortanca kelime) | 14 | 12 | 53 | 17,5 | 24 | sayılmadı |
| Bağlaç / 1.000 kelime | 18 | 22,4 | 14,9 | 11,7 | 27,3 | 22,7 |
| Noktalı virgül / 1.000 | 1,6 | 0 | 0,3 | 32,7 | 0 | 0 |
| İki nokta / 1.000 | 3,4 | 7,1 | 2,4 | 10,9 | 4,8 | 1,3 |
| "değil," / 1.000 | 0,7 | 0,7 | 0,2 | 5,9 | 0 | 0 |
| Kısa soru sorup cevaplama / 1.000 | 1,2 | 1,8 | 0,1 | 3,2 | 1,6 | sayılmadı |
| Üç nokta / 1.000 | 8,9 | 8,2 | 0,1 | 0 | 0 | 0 |
| Birinci kişi / 1.000 | 6,6 | 4,8 | 1,0 | 0,8 | 0,8 | 0,6 |
| Cümle sonu -dı | %20 | %20 | %12 | %8 | %7 | %17 |
| Cümle sonu -yor | %13 | %12 | %27 | %9 | %13 | %26 |
| Cümle sonu -dır | %6 | %4 | %10 | %11 | %3 | %3 |

Son üç sütun tek bir rehberin gövdesinin yayındaki hâli, ikinci yeniden yazımı ve dördüncü yeniden yazımı. Güçlü'nün tek cümlelik paragraf oranını bir yazıda satır satır alıntılanan şiir şişiriyor. Rehberde ve taslaklarda sık sorulan soruların kendisi de sayıma giriyor. Paragraf boyu ile kısa soru sorup cevaplama satırları ayrı betiklerle sayıldı ve [profil.py](../araclar/profil.py) içinde yok.

## Tablodan çıkanlar

Tür yazardan önce geliyor. Köşe yazısı ile dergi yazısı aynı ölçülerde ters uçta: beş kelime ve altı cümle %31'e karşı %6, üç nokta 8,9'a karşı 0,1, tek cümlelik paragraf %53'e karşı %20. Rehber kurum sesli bir açıklama yazısı, yani yakın olduğu tür dergi. Yakın olması aynı tür olduğu anlamına gelmiyor. Dergiyi vakit ayıran bir okur baştan sona okuyor, rehbere ise çoğu zaman bir soruyla gelen biri sayfayı tarayarak bakıyor ve elimizde dil modellerinden önce yazılmış web rehberlerinden bir derlem yok. Yalnız gazete ölçüldüğünde "en büyük fark cümle boyu yayılımı" diye yazmıştık. Bu yalnız köşe yazısına göre doğruydu, çünkü rehberin yayılımı (0,53) dergininkiyle (0,54) aynı.

Yayındaki rehberi iki türden de ayıran dört şey var. Noktalı virgül 1.000 kelimede 32,7, insan yazısında 0 ile 1,6 arasında. "değil," 5,9, insan yazısında 0,2 ile 0,7. İki nokta ve kısa soru sorup hemen cevaplamak da belirgin biçimde fazla.

Aynı rehberde 25 kelimeden uzun cümle, "-yor" ile biten cümle, uzun paragraf ve sıradan bağlaçlar da eksik. "Ancak", "Örneğin" ve "Ayrıca" rehberde hiç geçmiyor. Dergide 1.000 kelimede sırasıyla 1,6, 1,4 ve 0,7 kez geçiyorlar.

İkinci yeniden yazım yayılımda üç derlemin de altına (0,47), bağlaçta üçünün de üstüne (27,3) düştü. Eleştiriye göre ters yöne düzeltmenin sayılardaki karşılığı bu.

Tek bir insan üslubu yok. Sabah'ta 700 kelimeden çok yazısı olan 21 yazarın ortalama cümlesi 7,1 ile 21,0 kelime, beş kelime ve altı cümle oranı %8 ile %53 arasında değişiyor. Bilim ve Teknik'in 37 uzun yazısında ortalama cümle 10,6 ile 23,1, yayılım 0,37 ile 0,71, "-yor" ile biten cümle %1 ile %71 arasında. Her yazar kendi içinde tutarlı. Bu yüzden derlemin ortalaması hedef olamıyor ve ortalamadan uzak düşen bir taslak türün dışına çıkmış sayılmıyor.

Bilgi veren insan yazısı düzgün de değil. Gazetedeki doktor ve teknoloji köşeleri aynı bilgiyi yineliyor, resmî ve gündelik eki karıştırıyor. Dergide aynı yazının içinde "-dır" ile "-yor" yan yana duruyor. Bundan kasıtlı hata eklemek gerektiği sonucu çıkmıyor. Çıkan şey, tekdüzeliğin insan yazısında görülmediği.

## Yasak listesi insan yazısında

İlk yazım yönergemizde "yapay zekâ kalıbı" diye yasakladığımız ifadelerin çoğu derlemde duruyor. Bilim ve Teknik'te 1.000 kelimede geçme sayıları:

| Kalıp | 1.000 kelimede |
|---|---|
| "Günümüzde" | 0,64 |
| "Dolayısıyla" | 0,42 |
| "sadece ... değil" | 0,23 |
| "-maktadır / -mektedir" | 0,19 |
| "Sonuç olarak" | 0,16 |
| "dikkat çek-" | 0,16 |
| "olanak sağla-" | 0,14 |
| "önemli rol" | 0,13 |

Elle sayımla 36 uzun yazının en az 9'u tanımla açılıyor, en az 12'si geleceğe bakarak ya da konunun önemini söyleyerek kapanıyor. Güçlü altı yazısının beşini aynı özet formülüyle bitiriyor ve "Peki" ile yedi soru soruyor.

Gemini ile ChatGPT'nin işaret saydığı art arda kısa cümle, bağlaçsız bilgi cümleleri, tanımla açılış ve o hafta neyi anlatacağını haber veren sunuş cümlesi de aynı metinlerde bolca var.

Bu sayım kalıpların insan yazısında bulunduğunu gösteriyor, ayırt edici olup olmadıklarını göstermiyor. Model yazısından bir derlem ölçmedik ve bir kalıp iki tarafta da bulunup model yazısında çok daha sık geçiyor olabilir. Tek bir rehberde noktalı virgül ile "değil," için gördüğümüz buydu. Bizim yorumumuza göre liste, modelin bu tür yazılardan öğrendiği kurum Türkçesi klişelerini sayıyor. Yine de işe yarıyor, çünkü bugünün okuru bu kalıpları görünce şüpheleniyor. Ama bir metnin listeden temiz çıkması onu insan yazısı yapmıyor. Son üç cümle Claude'un yorumu, sayılar ölçüm.

## Yayındaki rehberlerde sayılanlar

Sitenin yayındaki 35 rehberi kalıp bakımından ayrıca sayıldı. Kelime düzeyi temizdi. "Sonuç olarak", "Bununla birlikte" ve "önemli bir rol" hiçbir rehberde geçmiyordu, izler ise yapıdaydı. Kelime listesiyle çalışan bir denetim bu rehberlerin hepsini temiz bulurdu.

"X değil, Y" kuruluşu 35 rehberin 34'ünde vardı. Yaklaşık 3.000 kelimelik bir rehberde 11, 5.000 kelimelik bir başkasında 16 kez geçiyordu.

Aynı bölüm iskeleti rehberden rehbere yineleniyordu: kısa cevap, ne yapar ne yapmaz, araştırmalar ne diyor, kime gerekir kime gerekmez, bakılacak sekiz nokta. Kısa cevap paragrafları bir tanım cümlesiyle açılıyor, art arda "-dır" ekleri ve noktalı virgül zinciriyle sürüyordu.

## Nasıl ölçüldü

[profil.py](../araclar/profil.py) metni boş satırlardan paragraflara, nokta, ünlem ve soru işaretinden sonra büyük harf ya da rakam gelen yerlerden cümlelere bölüyor. Kısaltmalardaki nokta cümle sonu sayılmıyor, köşeli parantez içindeki kaynak numaraları atılıyor. Cümle sonu son kelimenin ekine göre kabaca sınıflanıyor. Bağlaç sayımı 30 kelimelik sabit bir listeye bakıyor. "Kısa cümle dizisi" art arda en az üç cümlenin 7 kelime ve altında olması demek.

Bunların hepsi yaklaşık ölçüler. Cümle ayırıcı alıntı içindeki noktada, ek sınıflayıcı "-di" ile biten bir isimde yanılabiliyor. Bu yüzden tablodaki küçük farklar bir şey göstermez, anlam taşıyanlar noktalı virgüldeki yüz kat ya da "değil," için otuz kat gibi farklar.

## Sınırlar

Gazete derlemi tek bir gazetenin tek bir haftası. Dergi derlemi tek bir derginin üç sayısı ve üçü de Mart sayısı. Güçlü derlemi 2.684 kelime, yani bir sütun olmak için küçük. Rehber sütunu tek bir rehber ve anlamlılık sınaması yapılmadı. Derlemlerin 2015 Türkçesini ya da bir türün bütününü temsil ettiğini öne sürmüyoruz. Gösterdikleri şey bundan dar. İşaret sayılan kalıplar insan yazısında da bulunuyor ve iki tür birbirinden çok uzak duruyor.

Model yazısından bir derlem ölçülmedi. Tablo bu yüzden bir özelliğin insan yazısında bulunup bulunmadığını söylüyor, insanı makineden istatistiksel olarak ayırıp ayırmadığını söylemiyor. Dergi de rehberin türü sayılmaz, elimizdeki üç derlemin rehbere en yakını. Bu iki sınırı belgenin ilk hâlini okuyan ChatGPT ile Gemini gösterdi.

## Kendi türünüzü ölçmek

Metinleriniz rehber değilse, örneğin ürün açıklaması, bülten ya da basın duyurusu yazıyorsanız karşılaştırılacak insan yazısı da o türden olmalı.

Dil modellerinden önce yazılmış, sizin türünüzden metinleri gövde metni olarak bir klasöre koyun ve metinler telifliyse klasörü depoya eklemeyin. Sonra klasörü ve kendi metninizi birlikte verin:

```
python3 araclar/profil.py kendi-derlemim/ yayindaki-metin.txt
```

Bakılacak şey, yayındaki metninizin bütün insan sütunlarının dışına düştüğü ölçüler. Bizde bunlar noktalı virgül ile "değil," idi ve ikisi de okurun gözüne çarpan kalıplara karşılık geliyordu.

Sütunları hedef olarak kullanmayın, çünkü biz bunu önerdiğimizde ("bağlacı 15 civarında tut") çıkan şey yasak listesinin sayıyla yazılmış hâliydi. Taslak, konu ve okur belli olduktan sonra yazılıyor, sonra bir kez ölçülüyor. Ortalamadan uzak düşen bir ölçü derlemdeki tek tek yazıların aralığı içindeyse dokunulmuyor.
