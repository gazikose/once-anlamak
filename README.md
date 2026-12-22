# Önce anlamak

Bir metnin yapay zekâ ile yazıldığı nasıl anlaşılıyor ve öyle okunmayan bir metin nasıl yazılıyor, bunu 20 Aralık 2026'da Türkçe rehber yazıları üzerinde denedik. Bir özel ders ilan sitesinin rehberlerini, dil modeli yazdığı belli olmayacak şekilde yeniden yazmaya çalıştık. Aynı giriş paragrafı gün içinde dört kez yeniden yazıldı, iki dedektörden ve iki sohbet modelinin incelemesinden geçti, sonra dil modellerinden önce yazılmış yaklaşık 110.000 kelimelik gazete ve dergi yazısıyla karşılaştırıldı. Bu depo o günün kaydı.

İşe "yapay zekâ izini yüzde sıfıra indirmek" hedefiyle başladık ve hedefin yanlış kurulduğunu gördük. Yasak kalıp listesi, dedektör skoru ve insan yazısından çıkarılan sayılar sırayla denendi. Skor hiçbir şeyi ayırt etmedi, liste ile sayılar da metni iki ayrı biçimde mekanikleştirdi. Çalışmanın sahibi günün ortasında bunu iki cümleyle söyledi:

> Çözmeye çalıştığımız şey bir algoritma kurmamak. Problem de uyulan bir kurallar listesi olmasında başlıyor.

Depodaki her şey bu iki cümlenin açılımı. Yazı konuyu ve okuru anlamaktan çıkıyor. Liste ve ölçü ancak bitmiş taslağı okurken işe yarıyor.

Bizim bir günde vardığımız yeri Alper Çağlar'ın Dağ (2012) filminde bir sahne 58 saniyede anlatıyor. "Oğuz, anlamanı istiyorum, ezberlemeni değil" diye başlıyor. [Sahneyi YouTube'da izleyin](https://www.youtube.com/shorts/ed0N8K5B99Q).

Çalışma bir sitenin arama görünürlüğünü kaybetmesinin ardından başladığı için depoda yazının dışına çıkan bir belge de var. [Tedbir zinciri](belgeler/guncelleme-oncesi-tedbir-zinciri.md), bir sitenin Google core update (çekirdek güncelleme) ve spam güncellemelerinden önce kendisinde neye bakabileceğini Google'ın belgelerinden sıralıyor.

## Ne bulduk

1. Yasak listesine uyarak yazılan metin, ChatGPT'nin tespitiyle, yapay zekâ gibi yazmaması söylenmiş bir yapay zekâ gibi okunuyor. Eleştiriye göre ters yöne düzeltilen ikinci sürüm daha iyi çıkmadı, cümleleri ağırlaştı. Dört sürüm [bir paragrafın beş hâli](belgeler/bir-paragrafin-bes-hali.md) içinde yan yana duruyor.
2. Denediğimiz iki ücretsiz dedektör Türkçede model çıktısını insan yazısından ayırmadı. Üç ayrı model metni de "insan yazmış" çıktı, yani düşük skor bir şey kanıtlamıyor. İki gün sonra denediğimiz üçüncü bir araç ise bu deponun şablonuyla yazılmış metne %86-88 yapay zekâ, 2015'te yazılmış bir dergi metnine %2 dedi. Yani buradaki yaklaşım metni okur için iyileştiriyor, bir dedektörden geçmesini sağlamıyor. Ayrıntısı [dedektörler ve izler](belgeler/dedektorler.md) belgesinde.
3. "Yapay zekâ izi" diye sayılan kalıpların çoğu 2013-2015 arasında insanların yazdığı metinlerde de var. Köşe yazısı ile dergi yazısı aynı ölçülerde ters uçta duruyor, yani tek bir insan üslubu yok ve tür yazardan önce geliyor. Model yazısından derlem ölçmediğimiz için bu kalıpların ayırt edici olup olmadığını söyleyemiyoruz. Tablo [ölçüm](belgeler/olcum.md) belgesinde.
4. Sohbet modeline "bunu yapay zekâ mı yazdı" diye sormak ölçüm sayılmaz, ama gösterdikleri yerlerin bir bölümü bir editörün de çizeceği yerlerdi. Gemini, ChatGPT ve Claude'un nerede haklı çıkıp nerede yanıldığı, iki modelin bu belgeleri okuduktan sonra yaptığı düzeltmelerle birlikte [üç modelin görüşü](belgeler/uc-modelin-gorusu.md) belgesinde.
5. Üslup düzeltmesinin bir tavanı olduğunu düşünüyoruz. İçinde yaşanmış hiçbir şey olmayan paragrafta bu eksiği hiçbir yeniden yazım kapatmadı ve üç model de aynı yeri gösterdi. Bunu bir bulgu olarak yazmıyoruz, çünkü üç modelin aynı şeyi söylemesi bağımsız bir doğrulama olmuyor.
6. Tutan çalışma biçimi [yaklaşım](belgeler/yaklasim.md) belgesinde anlatılıyor. Kaynağından okuyarak yazmanın nasıl işlediği ve nerede eksik kaldığı [kaynaktan yazmak](belgeler/kaynaktan-yazmak.md) belgesinde.

## Depoda ne var

| Yol | İçinde ne var |
|---|---|
| [belgeler/yaklasim.md](belgeler/yaklasim.md) | Çalışma biçimi: yazmadan önce belli olması gereken üç şey, taslak bitince yapılan okuma, üslubun tavanı |
| [belgeler/bir-paragrafin-bes-hali.md](belgeler/bir-paragrafin-bes-hali.md) | Örnek olay: aynı paragrafın yayındaki hâli ve dört yeniden yazımı, her birinin neden öyle çıktığı |
| [belgeler/uc-modelin-gorusu.md](belgeler/uc-modelin-gorusu.md) | Gemini ve ChatGPT'nin eleştirileri, Claude'un cevapları, derlemle sınanınca hangisinin ayakta kaldığı |
| [belgeler/olcum.md](belgeler/olcum.md) | Dil modellerinden önce yazılmış üç derlem, ölçü tablosu ve tablodan çıkanlar |
| [belgeler/dedektorler.md](belgeler/dedektorler.md) | Dedektör sonuçları, arama motoru ve metinde kalan izler üzerine bildiklerimiz ve bilmediklerimiz |
| [belgeler/kaynaktan-yazmak.md](belgeler/kaynaktan-yazmak.md) | Mevzuata dayanan bir rehberi resmî kaynağından okuyarak yazarken yapılanlar ve dışarıda bırakılanlar |
| [belgeler/kendi-projenizde.md](belgeler/kendi-projenizde.md) | Bu yaklaşımı başka bir projeye taşımak isteyenler için sıra ve uyarılar |
| [belgeler/guncelleme-oncesi-tedbir-zinciri.md](belgeler/guncelleme-oncesi-tedbir-zinciri.md) | Bir sitenin Google core update (çekirdek güncelleme) ve spam güncellemelerinden önce kendisinde bakabileceği dokuz halka, Google'ın belgelerinden ve danışman gözlemlerinden. İkinci taslak |
| [belgeler/tedbir-zinciri-incelemesi.md](belgeler/tedbir-zinciri-incelemesi.md) | Tedbir zincirinin iki taslağına gelen itirazlar, hangisinin kaynakta doğrulandığı ve hangisinin kabul edilmediği |
| [sablon/CLAUDE.md](sablon/CLAUDE.md) | Projenizin köküne koyup doldurabileceğiniz yazım yönergesi |
| [araclar/profil.py](araclar/profil.py) | Bir metnin ya da bir klasör dolusu metnin üslup profilini iki derlemle yan yana basan betik |
| [kaynak/](kaynak/) | Okunan 186 yazının bağlantıları. Metinler telifli olduğu için yalnız bağlantılar ve toplu sayılar var |
| [ornekler/](ornekler/) | Kendi yazdığınız metinleri koyacağınız yer |

## Nasıl kullanılır

Önce [yaklaşım](belgeler/yaklasim.md) belgesini, ardından [bir paragrafın beş hâli](belgeler/bir-paragrafin-bes-hali.md) belgesini okuyun. Geri kalanı bu ikisinin dayanağı.

Kendi metinlerinizde uygulamak için [sablon/CLAUDE.md](sablon/CLAUDE.md) dosyasını projenize kopyalayıp baştaki proje bölümünü doldurun. Sıra ve dikkat edilecek yerler [kendi projenizde](belgeler/kendi-projenizde.md) belgesinde.

Bir taslağın nereye düştüğünü görmek için:

```
python3 araclar/profil.py taslak.txt
python3 araclar/profil.py kendi-derlemim/ taslak.txt
```

Betik yalnız Python 3 ister. Çıkan sayılar hedef olarak kullanılmaz. Neden kullanılmadığı [ölçüm](belgeler/olcum.md) belgesinde yazıyor.

## Bu depo ne için yazılmadı

Bir insanlaştırıcı (AI humanizer) sayılmaz, dedektör atlatmak için de yazılmadı. Hiçbir dedektörde sonuç garanti edilemez, ölçtüğümüz ikisinin skoru da zaten bir şey göstermedi. Bir metni kimin yazdığını saklamanın yolunu da anlatmıyor. Anlattığı şey, dil modeliyle çalışırken okurun işine yarayan ve kaynağı açık bir metnin nasıl çıktığı.

Sıralama kaybını geri getirmenin yolu da burada yok. Çalışmayı başlatan kayıp araştırıldığında öne çıkan olası etkenlerin hiçbiri üslupla ilgili değildi ve hangisinin belirleyici olduğu kesinleşmedi. Yeniden yazdığımız rehberler yayımlanmadı, yani üslubu değiştirmenin aramadaki etkisini ölçmedik. [Tedbir zinciri](belgeler/guncelleme-oncesi-tedbir-zinciri.md) belgesi de bir kurtarma tarifi sayılmaz. Google'ın belgelerinin bir siteye ne sorduğunu sıralıyor, uygulanıp sonucu ölçülmedi.

## Sınırlar

Buradaki her şey tek bir günde, tek bir sitenin metinleri üzerinde, yazan taraf olarak tek bir modelle ve yalnız Türkçede yapıldı. İki ücretsiz dedektör denendi. Gemini ve ChatGPT'ye soruları çalışmanın sahibi sordu ve bize yalnız cevaplar ulaştı, sorunun tam metni ve model sürümleri kayıtta yok. Derlemler bir gazetenin bir haftası ile bir derginin üç sayısından oluşuyor. Önerdiğimiz kör karşılaştırma testi yapılmadı. Model yazısından bir derlem ölçülmedi, yani hangi kalıbın insanı makineden ayırdığını söyleyemiyoruz. Son yeniden yazım, öncekileri eleyen sınamadan geçmedi. Belgelerde ölçülen şey ile yorum ayrı tutuldu ve yorumlar yorum olarak işaretlendi. Üç modelin aynı şeyi söylediği yerler bağımsız doğrulama sayılmadı.

## Kim yazdı

Yönü ve kararları çalışmanın sahibi verdi. Bu depodaki belgeleri, betiği ve ölçümleri Claude yazdı (Anthropic'in modeli, Claude Code içinde Fable 5.2). Gemini ve ChatGPT'nin eleştirilerini çalışmanın sahibi o modellere sorup getirdi. Belgelerin ilk hâlini iki model de okudu ve gösterdikleri yanlışlar düzeltildi. Yani bu belgeler de model çıktısı ve anlattıkları yöntemle yazıldı. Bir cümlede o yöntemin tutmadığını görürseniz bir kayıt açın, kendisi de malzeme olur.

## Lisans

Betik MIT lisansıyla, belgeler ve sayılar [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.tr) ile paylaşılıyor. Derlemdeki yazıların hakları yayıncılarında, bu yüzden depoda metinleri yok.

Belgeleri ya da sayıları kullanırken kaynak olarak "once-anlamak, gazikose, https://github.com/gazikose/once-anlamak, CC BY 4.0" yazmanız yeterli.

## In English

This repository is the record of one day (20 December 2026) spent trying to make model-written Turkish text stop reading as model-written. It isn't an AI humanizer and it won't get anything past a detector. We started out aiming for a zero on AI detectors and ended up dropping that aim. Writing to a list of banned patterns produced text that read like a model told not to sound like a model. Two free detectors couldn't tell model output from human writing in Turkish. Most of the usual AI writing tells, the kind found on lists of signs of AI writing, turned up in a corpus of about 110,000 words written by people between 2013 and 2015. We didn't measure a corpus of model output, so we can't say which of them actually set the two apart. What held up was plainer: know the subject and its sources, know the question the reader arrived with, write that, then read the draft the way an editor would. We also came to think style has a ceiling that only real material lifts, such as a named person's own words or data nobody else has. That stays a view, because three models agreeing on it isn't independent confirmation. One later document lists what a site can check in itself before Google's core updates and spam updates, drawn from Google's own documentation. A companion document records which of Gemini's and ChatGPT's objections to its two drafts held up against the source pages. The documents are in Turkish. `sablon/CLAUDE.md` is a writing-guidelines template (a CLAUDE.md file) you can copy into your own project. `araclar/profil.py` is a small script that profiles a Turkish text against two pre-LLM corpora.
