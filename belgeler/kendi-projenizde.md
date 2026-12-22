# Kendi projenizde

Bu belge, buradaki yaklaşımı kendi metinlerine uygulamak isteyen bir ekip ya da o ekibin çalıştırdığı bir yapay zekâ ajanı için yazıldı. Aşağıdaki sıra bir tarif sayılmamalı. Biz bu sırayla ilerleseydik günün ilk yarısını kaybetmezdik.

## Önce sorunun üslup olup olmadığına bakın

Buraya bir sıralama kaybından geldiyseniz önce kaybın nedenini araştırın. Bizim örneğimizde araştırmada öne çıkan olası etkenlerin hiçbiri üslupla ilgili değildi. Aynı olguları, aynı kaynakları ve aynı başlıkları taşıyan bir sayfanın yalnız üslubunu değiştirmenin aramada bir etkisi olup olmadığını da ölçmedik. Bir güncellemeden önce sitede neye bakılabileceği [tedbir zinciri](guncelleme-oncesi-tedbir-zinciri.md) belgesinde.

Üslup çalışmasından beklenebilecek olan, okurun metne güvenmesi, bir gazetecinin içinden bir cümleyi alıntılayabilmesi ve başka bir sitenin rehberi kaynak gösterebilmesi. Bunların olması için metnin içinde yalnız sizin bildiğiniz bir şeyin bulunması ve dayandığı kaynağın açık olması gerekiyor. Bu son cümle Claude'un yorumu, ölçülmüş bir sonuç sayılmaz.

## Yönergeyi yerleştirin

[sablon/CLAUDE.md](../sablon/CLAUDE.md) dosyasını projenizin köküne kopyalayın. Claude Code bu adı kendiliğinden okur. Başka bir araç kullanıyorsanız içeriği o aracın yönerge dosyasına taşıyın.

Baştaki proje bölümüne metinlerin kimin adına ve kime yazıldığını, marka dili ya da hukuk açısından bağlayıcı olan belgeyi yazın. Bu bölüm boş kalırsa model kendi varsayımlarıyla yazar. Bizde dışarıdaki bir model, sitenin daha önce aldığı iki kararı bilmediği için o kararlarla çelişen bir ana sayfa metni önerdi.

Ajana depoyu veriyorsanız önce [yaklaşım](yaklasim.md) ile [bir paragrafın beş hâli](bir-paragrafin-bes-hali.md) belgelerini okumasını isteyin. Şablondaki kalıp listesini yazarken izlenecek kurallar olarak alırsa birinci sürümümüzdeki sonucu alırsınız.

## Yayındaki metinlerinizi sayın

Yeniden yazmaya başlamadan önce elinizdekine bakın. Bizde kelime düzeyi temizdi ve iz yapıdaydı. 35 rehberin 34'ünde aynı karşıtlık kuruluşu, rehberden rehbere yinelenen aynı bölüm iskeleti ve noktalı virgül zinciri vardı. Kelime listesiyle çalışan bir denetim bunların hiçbirini görmezdi.

Metinlerinizin aynı bölümlerle ve aynı sırada ilerleyip ilerlemediğine, giriş paragraflarının aynı biçimde kurulup kurulmadığına ve hangi kuruluşun hemen her metinde geçtiğine bakın. Gövde metinlerinizi bir klasöre koyup `python3 araclar/profil.py klasor/` ile ölçerseniz noktalama ve cümle yapısındaki sapmaları görürsünüz. İskeleti ise okuyarak görürsünüz, betik onu saymıyor.

## Türünüzün insan yazısını bulun

Rehber, ürün açıklaması ve bülten ayrı türler. Karşılaştırma için dil modellerinden önce yazılmış, sizin türünüzden metinlere ihtiyacınız var. Nasıl ölçüleceği [ölçüm](olcum.md) belgesinin son bölümünde.

Bu adımda aranan şey bir hedef sayı olmamalı. Metinlerinizin hangi ölçülerde insan yazısının tamamen dışına düştüğünü ve "yapay zekâ izi" sandığınız şeylerden hangilerinin türünüzde zaten bulunduğunu görmeniz yeterli.

Okurunuzun metni nasıl okuduğuna da bakın. Biz rehberi bir dergiyle karşılaştırdık ve Gemini derginin okurunun vakit ayırdığını, bir soruyla gelen web okurunun ise sayfayı taradığını hatırlattı. Derlemden gelen uzun paragraf o okur için yük olabilir. Bunu sınamadık.

## Tek bir metinle başlayın

Bir metin seçin ve eski hâlini saklayın. Yazmadan önce üç şeyi yazıya dökün: bu konuda gerçekten ne biliniyor ve kaynağı ne, okur hangi soruyla geldi, ona ne söylenecek. Kaynakları özetlerinden okumayın ve ulaşamadığınız kaynağa dayanan bilgiyi dışarıda bırakın.

Taslak bitince editör gibi okuyun, okurun ihtiyaç duymadığı cümleyi atın, sonra bir kez ölçün.

Bütün metinlerinizi tek bir komutla, aynı tarifle yeniden yazdırmayı önermiyoruz. Bunu denemedik ve söylediğimiz bir çıkarımdan ibaret. Yayındaki rehberlerde bulduğumuz iz zaten aynı tarifin 35 kez uygulanmasının iziydi, yeni bir tarif de yeni bir ortak iskelet üretir.

## Gerçek malzemeyi toplayın

Her metinde modelin dolduramayacağı yerler çıkacak. Taslakta bunları `[buraya: ...]` diye işaretletin ve neyin gerektiğini açıkça yazdırın: kimin sözü, hangi sayı, hangi tarih.

Bu notların karşılığını, yani işi yapan birinin adıyla söylediği iki üç cümleyi, kendi verinizden bir sayıyı ya da yaşanmış bir olayı yalnız siz bulabilirsiniz. Bizim iki rehberimizde toplam dört not hâlâ açık ve rehberler için dışarıdan gelen her değerlendirme o eksiği gösterdi.

Notun yerine uydurma bir örnek koydurmayın. Okura gerçek diye sunulan uydurma bir deneyim olur.

## Cümleleri kimin yazdığı

Bir dedektörün baktığı şey metnin üslubundaki birkaç kalıp değil, kelimelerin nasıl seçildiği. Bunu ölçtük. Originality.ai'nin bir sürümü, bu depodaki şablonla yazılmış bir bölüme yapay zekâ, 2015'te bir derginin yazdığı bir metne insan dedi. Şablonun maddeleriyle metni daha doğru ve daha okunur yapmak bu skoru oynatmadı. Kaynağı doğru okumak, kalıpları atmak ve terimi okurun diline çevirmek, kelimeleri seçenin yine model olmasını değiştirmiyor. Sonuç ve sınırları [dedektörler](dedektorler.md) belgesinde.

Bu yüzden metnin bir insanın yazdığı gibi okunması ile bir dedektörden geçmesi aynı şey değil. İlki için buradaki çalışma biçimi yardımcı oluyor. İkincisi için bildiğimiz tek yol, cümleleri bir insanın yazması.

Buna göre iş şöyle bölünebilir. Model konuyu ve kaynağı okur, doğrular, iskeleti kurar ve notların yerini açar. Cümleleri siz, bir editör ya da metni zaten inceleyen kişi yazar. Modelin kurduğu bir iskeletin üstüne yazılan insan cümlelerinin bir dedektörü geçip geçmediğini ölçmedik. Söyleyebildiğimiz, modelin seçmediği kelimelerin istatistiğinin modele ait olmadığı.

Bunun bir maliyeti var. Tek kişi otuz beş rehberi bu yolla yazamaz. Ölçeklenmesi, cümleleri tek elden değil, metni zaten gören kişilere yazdırmakla olur. Modelin boşluğu üslupla ya da uydurma bir örnekle kapatmasına izin vermeyin, o boşluk gerçek malzeme ister.

## Eleştiriyi editör notu olarak okuyun

Bizde "bunu yapay zekâ mı yazdı" diye sorulan iki model her seferinde evet dedi ve gerekçe buldu. İlk turda bağlaç olmaması, ikinci turda bağlaç olması gerekçe oldu. Hükmü bir yana bırakın, gösterdiği yerlere bakın.

Her not için dört ihtimal var. Gerçek bir hata olabilir, o zaman düzeltin. İçeriğin kendisi olabilir, o zaman kalsın. Sizin bir kuralınızdan geliyor olabilir, örneğin kaynak numarası. Türün gereği olabilir, örneğin tanımla açılış. Son üçünde metni, eleştirilen özelliğin tersini yaparak düzeltmeyin. Biz bunu yaptık ve metin yayındaki hâlinden daha hantal çıktı.

Notu kabul etmeden önce sınayın. Biz bir eleştiriyi sınamadan kabul edip belgeye hata diye yazdık ve eleştiriyi yapan model sonradan kendisi geri aldı. Birkaç modelin aynı şeyi söylemesi de bağımsız bir doğrulama sayılmaz, çünkü benzer metinlerden ve aynı yaygın eleştirilerden beslenmiş olabilirler. Sınamak için modele güvenmeyi gerektirmeyen bir şeye bakın: dil bilgisi kuralına, derlemdeki sayıma ya da metnin önceki sürümüne.

Hüküm istiyorsanız modele hangisinin hangisi olduğunu söylemeden birkaç paragraf verin: sizinki, modelin kendi yazdığı ve bir insanın yazdığı benzer bir paragraf. İnsanınkini de işaretliyorsa verdiği hüküm bir şey ölçmüyor. Bu testi önerdik ama yapmadık.

Dışarıdaki modele ya da editöre projenizin kararlarını da verin. Kararları bilmeyen okuyucu doğru görünen ama sizin için yanlış olan öneriler getirir.

## Arayüz metnine aynı gözle bakmayın

Düğme, etiket, kart ve başlık düzyazı sayılmaz. Düzyazı için tuttuğumuz kayıt onlara uygulanınca metin uzuyor ve ağırlaşıyor. Orada okurun ilk bakışta anlayıp anlamadığına, söylenenin doğru olup olmadığına ve aynı bilginin sayfada kaç kez geçtiğine bakılır.

İki türde de aynı kalan şey doğruluk. Kısa bir kart, bir ayrıntıyı atarken söylediğinden fazlasını ima edebiliyor ve bu, hangi türde olursa olsun düzeltilmesi gereken bir doğruluk sorunu.

## Açık kalanlar

Burada anlatılan çalışma biçiminin okurda fark yarattığını ölçmedik. Dördüncü sürümü yalnız ChatGPT okudu ve metnin nasıl üretildiğini bilerek okudu. Bu sürüm hiçbir okura ya da dedektöre gösterilmedi ve kör karşılaştırma yapılmadı. Daha iyi olduğu söylenen bir dedektörün başka bir bölüme verdiği sonuç [dedektörler](dedektorler.md) belgesinde. Arama sonuçlarına etkisi bilinmiyor, çünkü taslakların hiçbiri yayımlanmadı.

Bunlardan birini kendi projenizde ölçerseniz sonucu bu depoya kayıt olarak eklemenizi isteriz. En çok merak ettiğimiz, hangisi olduğu söylenmeden verilen paragraflarda bir sohbet modelinin insan yazısını ayırıp ayıramadığı.
