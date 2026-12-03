# Dosya işlemleri

Kopyalama, taşıma, bağlantı oluşturma, bölme ve kodlama seçim üzerinde çalışır: etkin paneldeki işaretli dosyalar
ya da hiçbir şey işaretli değilse imleçteki dosya. Bunların çoğu, sonucun konacağı yer olarak diğer panelin
diziniyle açılır.

## Kopyalama ve taşıma

`F5` seçimi kopyalar, `F6` ise yeniden adlandırır ya da taşır. İkisi de aynı kutuyu açar: nereye gideceğini
söyleyen bir satır, kopyalama kipleri ve dört seçenek.

![Kopyala kutusu: nereye kopyalanacağı, orada zaten bulunan dosyalarla ne yapılacağı ve dört seçenek](shots/copy.svg)

### Nereye

Satıra yazdığınız şey ne olacağını belirler:

| Yazdığınız | Anlamı |
|---|---|
| Var olan bir dizin ya da `/` ile biten bir ad | Dosyalar o dizine gider |
| `*` ya da `?` içeren bir ad | Her dosya, gittiği yerde bu maskeye göre yeniden adlandırılır |
| Tek dosya seçiliyken başka herhangi bir ad | Dosyanın yeni adı |
| Birkaç dosya seçiliyken başka herhangi bir ad | Oluşturulup içine kopyalanacak bir dizin |

Maske ada ve uzantıya ayrı ayrı uygulanır: `*.bak` her dosyaya `bak` uzantısını verir. Noktasız bir maske adın
tamamını kapsar, bu yüzden `*` her adı olduğu gibi bırakır.

`F10` ya da *Ağaç* düğmesi dizini bir ağaçtan seçer. Satırda `Down`, daha önce kopyaladığınız yerlerin geçmişini
açar.

### Orada zaten bulunan dosyalarla ne yapılacağı

| Kip | Ne yapar |
|---|---|
| *Tümünün üzerine yaz* | Sormadan onların yerine yazar |
| *Tümüne ekle* | Her dosyayı orada zaten bulunanın sonuna ekler |
| *Üzerine yazmayı sor* | Her biri için sorar. Verilen yanıt geri kalanların tümü için geçerli kılınabilir |
| *Var olanları atla* | Onlara dokunmaz, diğerlerini kopyalar |
| *Eski dosyaları güncelle* | Bir dosyanın yerine yalnızca kopyalanan daha yeniyse yazar |

Sorduğunda, *Yeni ad* kopyaya bunun yerine başka bir ad vermenizi sağlar.

### Seçenekler

- *Boş alanı denetle*, hedefte yeterli yer yoksa kopyalamadan önce durur.
- *Öznitelikleri koru*, kopyalarda izinleri, sahibi ve zamanları korur. Korunamayan şey bildirilir; kopyalamanın
  kendisi yine de başarılı olur.
- *Bağlantıları izle*, bağlantının kendisini değil, gösterdiği şeyi kopyalar.
- *Kaynak dosyaları sil*, özgün dosyaları kopyalandıktan sonra siler; bu da kopyalamayı taşımaya çevirir.

Kip ve seçenekler Navigator'dan çıkana kadar hatırlanır.

### Çalışırken

İlerleme kutusu hızı ve kalan süreyi gösterir. *Arka plan*, çalışmaya devam edebilmeniz için kopyalamayı arka
plana gönderir: menü çubuğunda bir yüzde görünür ve ona tıklamak kutuyu geri getirir. Kopyalamanın arka plandayken
bir sorusu olursa yüzde bir `?` gösterir ve sizi bekler. *Durdur*, kopyalamadan vazgeçmeden önce sorar.

Kopyalanan dosyaların işaretleri kalkar; atlanan dosyalar işaretli kalır.

`Ctrl+Z` kopyalamayı geri alır; bkz. [Geri alma](#geri-alma).

## Dizin oluşturma

`F7` etkin panelde bir dizin oluşturur. Yol üzerindeki her dizini oluşturmak için `a/b/c` gibi bir yol, birkaç
dizin oluşturmak için de `;` ile ayrılmış birkaç ad yazın.

![Dizin oluştur kutusu, ad için bir satırla](shots/make-directory.svg)

## Hızlı ad değiştirme

`Shift+F6` ya da *Dosya > Ad araçları > Hızlı ad değiştir*, küçük bir kutuda imleçteki dosyanın yeni adını sorar.
Tek bir dosyayı bulunduğu yerde yeniden adlandırır; bir dosyayı taşımak ya da birkaç dosyayı bir maskeyle yeniden
adlandırmak için `F6` kullanın.

## Toplu ad değiştirme

`Alt+A` ya da *Dosya > Ad araçları > Toplu ad değiştir*, işaretli dosyaları tek bir desene göre yeniden
adlandırır. Alt yarıdaki liste, hiçbir şey yapılmadan önce her yeni adı gösterir; altındaki satır da bir ad
kullanılamadığında neyin yanlış olduğunu söyler: boş bir ad, içinde `/` olan bir ad, iki dosyaya aynı adın
verilmesi ya da zaten kullanılan bir ad.

![Toplu ad değiştirme kutusu: maskeler, arama ve değiştirme, seçenekler, sayaç ve eski ile yeni adların listesi](shots/multi-rename.svg)

Yeni ad üç adımda oluşturulur.

**Maskeler.** *Ad maskesi* adı, *Uzantı maskesi* uzantıyı oluşturur. Metin olduğu gibi alınır, köşeli parantez
içindeki bir yer tutucu ise değiştirilir:

| Yer tutucu | Karşılığı |
|---|---|
| `[N]` | Uzantısı olmadan eski ad |
| `[N3]` | Adın üçüncü karakteri |
| `[N2-5]` | İkinci ile beşinci arasındaki karakterleri |
| `[N2-]` | İkinci karakterden sonrası |
| `[N2,4]` | İkinciden başlayarak dört karakter |
| `[N-3-]` | Son üç karakter |
| `[E]` | Eski uzantı, aynı yollarla kesilmiş |
| `[P]` | Dosyanın bulunduğu dizinin adı, aynı yollarla kesilmiş |
| `[C]` | *Sayaç*, *Adım* ve *Rakam* değerlerinden bir sayaç |
| `[C10+5:3]` | 10'dan başlayan, 5'er artan ve üç basamaklı bir sayaç: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | Dosyanın değiştirilme tarihi ve saati |
| `[[]` `[]]` | Bir `[` ve bir `]` |

Boş bir uzantı maskesi adı noktasız bırakır.

**Arama ve değiştirme.** *Aranan* ve *Yerine*, maskelerin oluşturduğu adın tamamı üzerinde çalışır.

- *Düzenli ifade*, aramayı bir düzenli ifade olarak alır; bu durumda değiştirme metni bir grup için `\1`
  kullanabilir.
- *Büyük/küçük duyarlı*, büyük harfleri küçük harflerden ayırır.
- *Yalnızca ilk eşleşme*, her addaki eşleşmelerin tümünü değil, birini değiştirir.

**Harf durumu.** *Olduğu gibi*, *küçük*, *BÜYÜK*, *Her Kelime Büyük* ya da *Yalnız ilki*.

*Adları temizle*, üç adımdan önce adları onarır: UTF-8 olmayan baytlar seçtiğiniz *Kod sayfası* ile okunur,
denetim karakterleri `_` olur ve bir dizinde yalnızca büyük/küçük harfle ayrılan adlar numaralandırılır.

Adı aynı çıkan bir dosyaya dokunulmaz. Dosyalar arasında yer değiştiren adlar, `a`'dan `b`'ye ve `b`'den `a`'ya,
doğru biçimde yeniden adlandırılır.

### Temizlenmesi gereken adlar

*Dosya > Ad araçları > Bozuk adları seç*, paneldeki adını *Adları temizle* seçeneğinin değiştireceği her dosyayı
işaretler: geçerli UTF-8 olmayan bir ad, ayrıştırılmış Unicode biçiminde yazılmış bir ad, içinde denetim karakteri
olan bir ad ve bir başkasından yalnızca büyük harflerle ayrılan adlar. Ardından *Adları temizle* işaretliyken
`Alt+A` bunları yeniden adlandırır.

## Silme

`F8` ya da komut satırı boşken `Del`, sorduktan sonra seçimi siler. `Shift+F8`, `Shift+Del` ya da *Dosya > Tek
dosyayı sil*, ne işaretli olursa olsun imleçteki dosyayı siler.

![Bir dosyanın silinip silinmeyeceğini soran Sil kutusu, Alt dizinlerle sil seçeneğiyle](shots/erase.svg)

- *Alt dizinlerle sil*, dizinleri içindeki her şeyle birlikte, her biri için sormadan siler.
- *Çöp kutusuna taşı*, [Çöp Kutusu](drives.md#çöp-kutusu) kullanılıyorsa gösterilir. İşaretli değilse dosyalar
  kalıcı olarak silinir.

*Alt dizinlerle sil* olmadan, boş olmayan bir dizin ve yazamadığınız dosyalar için size sorulur; her soru geri
kalanların tümü için yanıtlanabilir. Hangi soruların sorulacağı ayarların [Onaylar](settings.md#onaylar)
sayfasında belirlenir.

Uzun bir silme işlemi, kopyalama gibi arka plana gönderilebilir.

## Geri alma

`Ctrl+Z` ya da *Dosya > İşlemi geri al*, son dosya işlemini geri alır; yeniden basmak, en fazla elli olmak üzere
ondan öncekini geri alır. Ne yapacağını söyler ve önce sorar.

| İşlem | Geri almanın yaptığı |
|---|---|
| Bir kopyalama, `F5` ya da bir yapıştırma | Kopyalamanın oluşturduğunu kaldırır, ama yalnızca o zamandan beri hiçbir şeyin değiştirmediği dosyaları: diskte Çöp Kutusu'na, başka yerlerde kalıcı olarak |
| Bir taşıma, `F6` ya da kesip yapıştırma | Dosyaları geri taşır |
| Bir ad değiştirme, `F6`, `Alt+F6`, `Shift+F6` ya da `Alt+A` | Eski adları geri verir |
| [Çöp Kutusu](drives.md#çöp-kutusu)'na silme | Dosyaları Çöp Kutusu'ndan geri yükler |
| `F7` ile oluşturulan yeni dizin | Hâlâ boşsa onu kaldırır |

Bir kopyalamanın ya da taşımanın yerine yazdığı dosya kalıcı olarak gitmiştir; soru bunlardan kaç tane olduğunu
söyler. Kalıcı silme, öznitelikler ve bağlantılar geri alınamaz; bir arşive ya da arşivden yapılan kopyalama veya
taşıma da geri alınamaz. İşlem listesi Navigator kapanana kadar sürer ve tüm dosya yöneticisi pencereleri
tarafından paylaşılır. Komut satırında metin varken `Ctrl+Z` komut satırına bırakılır.

## Dosya öznitelikleri

`Alt+E` seçimin özniteliklerini değiştirir. Yalnızca değiştirdiğiniz şey uygulanır, bu yüzden başka yönlerden
farklı olan dosyalar farklılıklarını korur. *Özyineleme*, değişikliği dizinlerin içindeki her şeye de uygular.

![Dosya öznitelikleri kutusu Mod sayfasında: izin bitleri, sekizli kip, kullanıcı, grup ve tarih](shots/file-attributes.svg)

- *Mod* izinleri içerir: sahip, grup ve diğerleri için okuma, yazma ve çalıştırma ızgarası, aynısının sekizli
  sayı hâli, sahip ve grup, tarih ve saat. Izgarada `R`, `W` ve `X` bütün bir satırı işaretler.
- *ACL*, kipin ötesindeki erişim denetimi girdilerini listeler; onları ekler, düzenler ve kaldırır.
- *Xattr*, genişletilmiş öznitelikleri listeler.
- *Bayraklar*, değiştirilemez ve yalnızca eklenebilir gibi dosya sistemi bayraklarını içerir.

`?` gösteren bir kutu, dosyaların orada farklı olduğu anlamına gelir; her dosyayı olduğu gibi tutmak için ona
dokunmayın.

### ACL girdileri

*ACL* sayfasındaki *Ekle* ve *Düzenle* tek bir girdi açar. *Tür* bir kullanıcıyı mı yoksa bir grubu mu
adlandırdığını söyler, *Ad* hangisi olduğunu seçer, *İzinler* de *Okuma*, *Yazma* ve *Çalış.* değerleridir.
*Varsayılan, yeni dosyalara geçer*, onu bir dizinin varsayılan girdisi yapar: dizinin içinde oluşturulan şey onu
devralır.

### Genişletilmiş öznitelikler

*Xattr* sayfasındaki *Ekle* ve *Düzenle* tek bir öznitelik açar: *Ad* ve *Değer*. Bir değer metindir ya da `0x`
ardından onaltılık rakamlar veya `0s` ardından base64'tür. Değeri çevreleyen tırnaklar onu metin olarak tutar.

## Bağlantılar

`Shift+F5`, adını verdiğiniz dizinde seçime bağlantılar oluşturur.

![Bağlantı oluştur kutusu: bağlantının gideceği yer, sembolik ya da sabit ve Göreli bağlantı seçeneği](shots/links.svg)

- *Sembolik bağlantı*, özgün dosyanın yolunu tutan küçük bir dosya oluşturur. Bir dizini ve başka bir diski
  gösterebilir.
- *Katı bağlantı* bir dosyaya ikinci bir ad verir. Yalnızca dosyalar için ve yalnızca aynı dosya sisteminde
  çalışır.
- *Göreli bağlantı*, yolu bağlantıya göre yazar; böylece bağlantı ve özgün dosya birlikte taşınabilir. Yalnızca
  sembolik bağlantılar için geçerlidir.

*Dosya > Bağlantılar* daha fazlasını sunar: bir bağlantının gösterdiği yeri düzenleme, bağlantıları göreli ya da
mutlak yapma, bozuk bağlantıları işaretleme ve sabit bağlantılı bir dosyanın sahip olduğu her adı gösterme.

### Bağlantıların gösterdiği yeri değiştirme

*Dosya > Bağlantılar > Bağlantı hedefini düzenle*, seçili sembolik bağlantıları değiştirir.

- Tek bir bağlantı seçiliyken, bir satır düzenlemeniz için onun hedefini tutar. *Göreli bağlantı*, yeni hedefi
  bağlantıya göre yazar.
- Birkaç bağlantı seçiliyken, *Aranan* ve *Yerine* her hedefin aynı kısmını değiştirir; taşınmış bir ağacın
  gerektirdiği de budur.

*Göreli yap* ve *Mutlak yap*, seçili her bağlantının hedefini öbür biçimde yeniden yazar ve aynı dosyaya ulaşır.
*Bozuk bağlantıları seç*, paneldeki hiçbir yeri göstermeyen her bağlantıyı işaretler: liste simge göstermediğinde
`!` ile imlenenler.

### Bir dosyanın her adı

Sabit bağlantıları olan bir dosyanın, belki farklı dizinlerde, birkaç adı vardır. *Dosya > Bağlantılar > Katı
bağlantıları göster*, imleçteki dosyanın kendi dosya sisteminde sahip olduğu her adı bulur ve
[Dosya bul](panels.md#dosya-bulma)'un bulduklarını listelediği gibi bunları panelde listeler; `..` üzerinde `Enter`
geri döner. Okumanıza izin verilmeyen dizinler atlanır, bu yüzden dosyanın sahip olduğundan daha az ad
bulunabilir. Ayrıntılı görünümün *Bağlantı* sütunu, bir dosyanın kaç adı olduğunu gösterir.

## Bölme ve birleştirme

*Dosya > Böl/birleştir* imleçteki dosya üzerinde çalışır; ikisinden hangisini yapacağına dosyanın adı karar verir.

### Bölme

Herhangi bir sıradan dosya, adını verdiğiniz dizinde `NAME.001`, `NAME.002` vb. adlı parçalara bölünür.

![Dosyayı böl kutusu: parçaların gideceği yer, bir parçanın boyutu ve sağlama dosyası seçeneği](shots/split.svg)

- *Parça boyutu* her parçanın boyutudur: bir bayt sayısı ya da `100M` veya `1.44M` gibi ardından `K`, `M` ya da
  `G` gelen bir sayı.
- *Sağlama dosyası yaz (.crc)* ayrıca dosyanın adını, boyutunu ve sağlama toplamını tutan `NAME.crc` dosyasını
  yazar. Bununla birleştirilmiş dosya denetlenebilir.

Bir parçadan büyük olmayan bir dosya bölünmez. Total Commander, Double Commander ve 7-Zip bu parçaları
birleştirebilir.

### Birleştirme

Bir parça (`NAME.001`) ya da bir kümenin `NAME.crc` dosyası üzerinde komut, dosyayı adını verdiğiniz dizinde
yeniden bir araya getirir. Parçaları biri eksik olana kadar sırayla okur. Bir `.crc` dosyasıyla sonucu da denetler;
sağlama toplamı uyuşmazsa dosya tutulur ve size bildirilir.

## UU kodlama ve çözme

UU kodlama, herhangi bir dosyayı yalnızca metne izin verilen yerlere gönderilebilecek düz metne dönüştürür.

### Kodlama

`Ctrl+F7`, imleçteki dosyayı `NAME.uue` olarak kodlar. Büyük bir dosya, her biri bir dosya olan bölümler hâlinde
yazılır.

![UU kodlama kutusu: yazılacak dosya, önekler, sağlama düzeyi, bölüm başına satır ve satır sonları](shots/uu-encode.svg)

- *Önekler* verilerden önce satırlar ekler: dosyanın tarihi ve saati, kullanılan karakter tablosu ve istatistikler.
- *Sağlama düzeyi*, çözerken hasarın bulunabilmesi için sağlama toplamları ekler: hiç, dosyanın tamamı için, her
  bölüm için, her satır için ya da 64 bitlik olan.
- *Bölüm başına satır*, bir bölüme kaç veri satırı gideceğidir.
- *Çıktı biçimi* satırların nasıl biteceğini seçer: DOS'taki gibi ya da UNIX'teki gibi.

### Çözme

`Ctrl+F8`, imleçteki dosyayı adını verdiğiniz dizine çözer. Bir dosya, kodlanmış birkaç dosyayı ve bunların
bölümlerini herhangi bir sırada tutabilir.

- *Var olanları denetle*, zaten orada bulunan bir dosyanın yerine yazmadan önce sorar.
- *Hata iletilerini göster*, verilerde bulunan her hatayı gösterir.
- *Bozuk dosyaları kaydet*, verileri hasarlı olsa bile bir dosyayı yazar.

## Sağlama toplamları

Bir sağlama listesi her dosyanın bir özetini tutar; böylece dosyalar daha sonra hasar ya da değişiklik için
denetlenebilir.

![Sağlama toplamı hesapla kutusu: beş algoritma, tek liste ya da dosya başına bir liste ve listenin adı](shots/checksums.svg)

*Dosya > Kodlama > Sağlama toplamları > Hesapla*, işaretli dosyaların ve işaretli bir dizinin içindeki her şeyin
özetini hesaplar.

- *Algoritma*: *MD5*, *SHA-1*, *SHA-256*, *SHA-512* ya da *BLAKE2b*.
- *Tüm dosyalar için tek liste*, adı *Liste dosyası* satırında verilen tek bir liste yazar. *Her dosyaya ayrı
  liste*, her dosyanın yanına bir liste yazar.

*Doğrula*, işaretli listeleri ya da imleçteki listeyi okur, adını verdikleri dosyaların özetini yeniden hesaplar
ve kaçının eşleştiğini bildirir. Eşleşmeyen ya da eksik olan dosyalar *Sorunlar* altında listelenir.

Listeler `md5sum`, `sha256sum` ve benzerlerinin yazdığı ve denetlediği listelerdir; böylece her iki taraf da
diğerininkini doğrulayabilir. Bir listenin algoritması `.sha256sum`, `.sha256` ya da `SHA256SUMS` gibi adından,
yoksa özetlerinin uzunluğundan anlaşılır.

## Şifreleme

*Dosya > Kodlama > Şifreleme*, dosyaları GnuPG (`gpg`) ya da `age` ile şifreler ve şifrelerini çözer. Kurulu
olmayan bir program soluk gösterilir.

![Dosyaları şifrele kutusu: program, bir parola ya da alıcıların anahtarları ve iki seçenek](shots/encryption.svg)

*Şifrele*, işaretli dosyalar ve işaretli bir dizinin içindeki her şey üzerinde çalışır. Her dosya kendi yanına
`NAME.gpg` ya da `NAME.age` olarak yazılır.

- *Program*: *GnuPG (gpg)* ya da *age*.
- *Şifreleme*: iki kez yazılan bir *Parola* ile ya da *Alıcı anahtarları* ile. Alıcılar boşluklarla ayrılır:
  gpg için anahtar kimlikleri ya da parmak izleri, age için anahtarlar ya da anahtar dosyaları. *Anahtar*
  gpg'nin anahtarlarından seçer.
- *ASCII zırhı*, şifrelenmiş dosyaları metin olarak yazar; gpg bunları `NAME.asc` olarak adlandırır.
- *Özgünleri sil*, şifrelenmiş kopyası yazıldıktan sonra her dosyayı kaldırır.

*Şifreyi çöz*, işaretli şifrelenmiş dosyalar ya da imleçteki dosya üzerinde çalışır ve her birini, sonu olmadan
adıyla, kendi yanına geri yazar. Parola yalnızca bir dosya gerektirdiğinde ve hepsi için bir kez sorulur.

## Metni dönüştürme

*Dosya > Kodlama > Metni dönüştür*, işaretli metin dosyalarını ya da imleçtekini başka bir kodlamayla veya başka
satır sonlarıyla yeniden yazar. Her dosya yerinde değiştirilir.

![Metin dosyalarını dönüştür kutusu: yazılacak kodlama, diğer dosyaların nasıl okunacağı ve satır sonları](shots/convert-text.svg)

- *Kodlama*, dosyaların yazılacağı kodlamadır.
- *UTF-8 olmayanı oku*, UTF-8 olmayan ve bayt sırası işareti bulunmayan bir dosya için varsayılan kodlamadır. Hiçbiri
  seçilmezse böyle bir dosyaya dokunulmaz.
- *Satır sonları*: *Aynen bırak*, *LF (Unix)*, *CRLF (DOS, Windows)* ya da *CR (eski Mac)*.
- *Dosya zamanlarını koru*, yeniden yazılan her dosyaya sahip olduğu zamanı verir.

İkili görünen bir dosyaya, metnini seçilen kodlamanın yazamadığı bir dosyaya ve çok büyük bir dosyaya dokunulmaz
ve size nedeni söylenir. Değişmeden çıkacak bir dosya yazılmaz.

## Şununla aç

*Dosya > Şununla aç*, imleçteki dosyayı masaüstünün uygulamalarından birinde açar; uygulama, dosyanın türünü
işleyenlerin listesinden seçilir ve olağan olan ilk sıradadır.

- *Diğer uygulamalar*, kurulu diğer tüm uygulamaları listeler.
- *Varsayılan yap*, türün bundan sonra açılacağı uygulamayı seçer ve hiçbir şey açmaz.
- *Komut* kendi komut satırınızı sorar. İçindeki `!.!` dosyanın yerine geçer; o olmadan dosyanın adı sona eklenir.
  Komut konsolda çalışır ve her uzantı kullanılan komutların geçmişini tutar.

Masaüstünün `gio` aracını ya da KDE'nin araçlarını gerektirir; ayarların [İletişim](settings.md#i̇letişim)
sayfasındaki *Masaüstü tümleştirmesi* seçeneğine bakın. Sunucudaki bir dosya önce getirilir. Bir uygulamanın
değiştirdiği şey geri gönderilmez; *Komut* ile yapılan değişiklikler ise komut bittiğinde gönderilir.

`extensions.ini` içindeki hiçbir girdinin üstlenmediği bir dosya üzerinde `Enter` de, [Dosya
panelleri](settings.md#dosya-panelleri) sayfasında *Diğer dosyalar masaüstüne* işaretliyken, dosyayı masaüstünün
uygulamasında açar.

## Yazdırma

`Ctrl+F9` ya da *Dosya > Yazdır*, sorduktan sonra seçili dosyaları yazdırır. Dosyalar `lp` ile, `lp` yoksa `lpr`
ile sistemin yazıcısına gider; bunlar `$PRINTER` üzerinde ya da varsayılan yazıcıda yazdırır. Dizinler atlanır ve
her dosyanın işareti yazıcıya gittikten sonra kaldırılır. Düzenleyici kendi metnini `F8` ile yazdırır.
