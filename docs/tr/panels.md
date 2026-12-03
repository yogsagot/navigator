# Paneller

Dosya yöneticisi, her biri bir dizinin dosyalarını listeleyen iki paneli yan yana gösterir. Bunlardan biri etkindir:
imleç çubuğu ondadır, komutlar onun dosyaları üzerinde çalışır ve bir sonucun konacağı yer olarak genellikle diğer
panelin dizinini önerir.

![Bir panel: önce dizinler, sonra boyutlarıyla dosyalar ve imlecin altındaki dosya hakkında üç satır](shots/panel.svg)

## Dolaşma

| Tuş | Ne yapar |
|---|---|
| `Tab` | Diğer panele geçer |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | İmleci hareket ettirir |
| `Enter` | Bir dizine ya da arşive girer, bir programı çalıştırır ya da bir dosyayı açar |
| `Backspace`, `Ctrl+PgUp` | Üst dizine gider |
| `Ctrl+\` | Kök dizine gider |
| `Ctrl+R` | Dizini yeniden okur |
| `Alt+Backspace` | Bulunduğunuz dizinleri listeler |
| `Alt+=` | Aynı dizini diğer panelde gösterir |
| `Ctrl+U` | İki panelin yerini değiştirir |

Harf yazmak, panellerin altındaki komut satırına yazar; bkz. [komut satırı](console.md).

Bir panel, dizininde bir şey değiştiğinde onu kendiliğinden yeniden okur.

## Görünümler

`Ctrl+Y` bir panelin üç görünümü arasında geçiş yapar:

![Ayrıntılı görünümde bir panel: her dosyanın adı, boyutu, öznitelikleri ve tarihi sütunlarda](shots/panel-detailed.svg)

- *Basit*: adlar ve boyutlar.
- *Ayrıntılı*: adlar ile birlikte boyut, öznitelikler, sahip ve tarih sütunlarda. `Alt+K` sütunları seçer.
- *Liste*: yalnızca adlar, birkaç sütunda.

Basit ve ayrıntılı görünümlerde `Left` ve `Right` uzun adları kaydırır. Ayrıntılı görünümde bir sütunun başlığına
tıklamak o sütuna göre sıralar, ikinci bir tıklama sırayı tersine çevirir.

`Ctrl+H` gizli dosyaları gösterir ya da gizler, `Alt+I` ise listenin altındaki satırları gösterir ya da gizler.

## Sıralama

`Alt+B` bir panelin sırasını seçer: ada, uzantıya, boyuta, zamana, özniteliklere, sahibe ya da türe göre, her biri
iki yönde, ya da sırasız. Dizinler dosyalardan önce listelenir.

## Dosyaları işaretleme

Komutlar işaretli dosyalar üzerinde, hiçbiri işaretli değilse imlecin altındaki dosya üzerinde çalışır.

| Tuş | Ne yapar |
|---|---|
| `Ins` ya da komut satırı boşken `Space` | Dosyayı işaretler ya da işaretini kaldırır ve aşağı iner |
| `Gray +` | Bir maskeye uyan dosyaları işaretler |
| `Gray -` | Bir maskeye uyan dosyaların işaretini kaldırır |
| `Gray *` | İşaretleri tersine çevirir |
| `Ctrl+A` | Her şeyi işaretler |

Fareyle, orta düğme bir dosyayı işaretler ve onunla sürüklemek geçilen her dosyayı işaretler. Sol tıklamayla
birlikte `Shift` ya da `Ctrl`, imleçten tıklanan dosyaya kadar işaretler.

Listenin altındaki satırlar kaç dosyanın işaretli olduğunu ve toplam boyutlarını söyler.

## Hızlı arama

`Ctrl+S` ada göre bir arama başlatır: ilk harfleri yazın, imleç bu harflerle başlayan ilk ada gider. `Ctrl+S`
yeniden bir sonrakine gider. `Esc` aramayı bitirir; başka herhangi bir tuş aramayı bitirir ve normalde yaptığı şeyi
yapar, böylece `Enter` doğrudan bulunan dizine girer.

## Pano üzerinden kopyalama

`Ctrl+C` seçimi kopyalar, `Ctrl+X` keser; başka bir dizinde `Ctrl+V` dosyaları oraya yapıştırır ve
[Kopyalama ve taşıma](file-operations.md#kopyalama-ve-taşıma) gibi soru sorar. `Esc` dosyaları unutur. Bu tuşlar komut
satırı boşken panelde çalışır.

## Diğer taraf

Etkin olmayan taraf, panelin yerinde başka bir şey gösterebilir:

| Tuş | Ne gösterir |
|---|---|
| `Ctrl+T` | Bir dizin ağacı |
| `Ctrl+Q` | İmlecin altındaki dosyanın hızlı görünümü |
| `Ctrl+L` | Dizin, disk ve imlecin altındaki dosya hakkında [bilgi](#bilgi-paneli) |

Aynı tuş paneli geri getirir. `Ctrl+F1` ve `Ctrl+F2` sol ve sağ tarafı gizler, `Ctrl+P` etkin olmayan tarafı
gizler, `Alt+Left` ve `Alt+Right` ise iki taraf arasındaki ayırıcıyı kaydırır.

`Alt+F12` Miller sütunlarına geçer: yol üzerindeki her dizin için bir tane olmak üzere bir dizi dar sütun ve imlecin
altındakinin bir önizlemesi.

![Miller sütunları: src dizini, onun içindeki navkit dizini ve imlecin altında widget.py, ardından widget.py metninin başı](shots/miller.svg)

## Bilgi paneli

`Ctrl+L` etkin panel hakkındaki bilgiyi diğer panelin yerine koyar, yeniden `Ctrl+L` paneli geri getirir. Siz
hareket ettikçe etkin paneli izler:

![Bilgi paneli: dizin ve toplamları, imlecin altındaki dosya ile türü, boyutu, zamanları, öznitelikleri, sahibi ve bağlantıları, diskin boyutu, boş alanı ve etiketi, ve bellek](shots/info-panel.svg)

- dizinin adı, kaç dosya barındırdığı ve bunların boyutu;
- imlecin altındaki dosya: türü, boyutu, zamanları, öznitelikleri, sahibi, bağlantı sayısı ve inode'u. Bir resim,
  bir ses, bir video, bir PDF ve bir program daha fazlasını alır: piksel cinsinden boyutu, süresi, akışları,
  sayfaları ya da bir programın gerektirdiği kitaplıklar. Bir sesin ya da videonun aldıkları FFmpeg'in `ffprobe`
  programını gerektirir;
- dizinin bulunduğu dosya sistemi: boyutu, boş alanı ve aygıtı ya da etiketi. Bir sunucuda, sunucu ve bağlantının
  nasıl kurulduğu; bir arşivde, arşiv;
- bilgisayarın belleği, programların hâlâ kullanabileceği miktar ve Navigator'ın kendisinin kullandığı;
- dizinin bilgi dosyası, `DirInfo` ya da `File_ID.DIZ`, varsa.

Sığandan fazlası olduğunda `Tab` klavyeyi içine taşır, böylece oklarla, `PgUp` ve `PgDn` ile kaydırabilirsiniz;
fare tekerleği de kaydırır. Ayarların [Bilgi paneli](settings.md#bilgi-paneli) sayfası hangi satırların
gösterileceğini seçer.

## Birden fazla dosya yöneticisi

`Ctrl+F3` başka bir dosya yöneticisi penceresi açar. Pencereler arasında geçiş için bkz. [Pencereler](windows.md).

## Dosya maskeleri

Birçok kutu bir dosya maskesi alır. Maske, `;` ile ayrılmış bir ya da daha fazla kalıptır; burada `*` herhangi bir
metin, `?` ise herhangi bir tek karakter yerine geçer. `-` ile başlayan bir kalıp, uyduğu şeyi dışarıda bırakır ve
bir ada uyan son kalıp karar verir: `*;-*.bak` yedekler dışındaki her dosyadır.

## Panel seçenekleri

`Alt+S` ya da *Panel > Panel ayarları*, etkin panelin dosyalarını nasıl listeleyeceğini belirler. Her yeni panel
için aynı seçenekler [ayarların](settings.md#panel-varsayılanları) *Panel varsayılanları* sayfasındadır.

- *Sıralama* sırayı seçer: ada, uzantıya, boyuta, zamana, özniteliklere, sahibe ya da türe göre, ya da sırasız.
  *Ters sıra* onu tersine çevirir.
- *Dizin boyutu* her dizinin boyutunu hesaplar ve gösterir.
- *Geçerli dosya*, *Seçili dosyalar*, *Toplamlar* ve *Boş alan* listenin altında gösterilen satırları seçer.
- *Dosya vurgusu* dosyaları türlerine göre renklendirir.
- *Çalıştırılabilirler önce* ve *Arşivler önce* bu dosyaları diğerlerinden önce listeler.
- *Maske* paneli bir [maskeye](#dosya-maskeleri) uyan dosyalarla sınırlar.

## Filtre

`Alt+Del` ya da *Panel > Seçim > Gelişmiş filtre*, panelin hangi dosyaları göstereceğini uzantılarına göre seçer.
Kutu `*` maskesini ve dizinde bulunan her uzantı için bir maske listeler.

![Filtre kutusu: dizindeki her uzantı için bir maske, ikisi işaretli](shots/filter.svg)

- `Space` ya da `Ins` bir maskeyi işaretler ve sonrakine geçer. `+` hepsini işaretler, `-` hiçbirini, `*` ise
  işaretleri tersine çevirir.
- *Göster* panelin işaretli maskeleri, hiçbiri işaretli değilse imlecin altındakini göstermesini sağlar.
- *Gizle* panelin bunları dışarıda bırakmasını sağlar.
- *Kapat* kutuyu kapatır. Kutu *Göster* ve *Gizle* sonrasında açık kalır, böylece seçmeye devam edebilirsiniz.

`*` seçmek yeniden her şeyi gösterir.

## Dosya bulma

`Alt+F7` ya da *Dosya > Bul*, dosyaları adlarına ve içeriklerine göre arar.

![Dosya bul kutusu: bir dosya maskesi, aranan metin, seçenekler ve kapsam](shots/find-file.svg)

- *Maske* hangi adların aranacağıdır. `*` ve nokta içermeyen düz bir sözcük, onunla başlayan her adı bulur.
- *Aranan metin* aramayı bu metni içeren dosyalarla sınırlar. Yalnızca ada göre aramak için boş bırakın.

### Seçenekler

- *Gelişmiş arama*, *Koşullar* düğmesiyle belirlenen sınırları da uygular.
- *Büyük/küçük duyarlı* metinde büyük harfleri küçük harflerden ayırır.
- *Alt dizinlerde* alt dizinlere de bakar.
- *Tam kelimeler* daha uzun bir sözcüğün parçası olan metni atlar.
- *Düzenli ifade* metni satırlar boyunca eşleştirilen bir düzenli ifade olarak okur.

### Kapsam

- *Tüm disk* panelin bulunduğu diskin tamamında arar.
- *Geçerli dizin* panelin dizininde arar.
- *Tüm sürücüler* her diskte arar.

### Sonuçlar

Bulunan dosyalar panelde, *Bul:* ve maske başlığıyla listelenir. Onları orada diğer dosyalar gibi görüntüleyebilir,
düzenleyebilir, kopyalayabilir ve silebilirsiniz; panelin altındaki satır her birinin hangi dizinde olduğunu söyler.
`..` üzerinde `Enter` aramayı başlattığınız dizine geri döner.

### Gelişmiş arama

*Koşullar* düğmesi, *Gelişmiş arama* işaretliyken geçerli olan sınırları belirler:

- *Şu tarihten sonra* ve *Şu tarihten önce* dosyaları değiştirildikleri zamana göre sınırlar. Tarihler
  yıl-ay-gün olarak yazılır, örneğin `2026-01-31`.
- *Boyut büyük* ve *Boyut küçük* onları boyuta göre sınırlar.
- *Tür* onları çalıştırılabilir dosyalarla, sembolik bağlantılarla, gizli dosyalarla, salt okunur dosyalarla ya da
  kırık bağlantılarla sınırlar.

*Temizle* her sınırı kaldırır.

### Dosyalarda değiştirme

`Alt+Shift+F7` aynı kutuyu bir satır fazlasıyla, *Yerine* satırıyla açar. Dosyaları aynı şekilde bulur ve her
birindeki metni değiştirir.

## Liste dosyası oluşturma

`Alt+L` ya da *Panel > Liste dosyası oluştur*, işaretli dosyaların adlarını bir metin dosyasına yazar.

![Liste dosyası oluştur kutusu: listenin adı, her dosya için bir eylem ve iki seçenek](shots/make-list.svg)

- *Dosya adı* yazılacak dosyadır. Zaten varsa, onu değiştirmek mi yoksa sonuna eklemek mi istediğiniz sorulur.
- *Eylem*, doldurulduğunda listeyi bir betiğe dönüştürür: her dosya için bir satır, dosyanın adı verdiğiniz metnin
  içine konur. Dosya başına birkaç satır `;` ile ayrılır.
- *Yolları liste dosyasına kaydet* her dosyanın yalnızca adını değil, tam yolunu yazar.
- *Yol gerekliliğini otomatik belirle* yalnızca liste dosyasının kendi dizininde olmayan bir dosya için yol yazar.

Bir eylemde şunlar her dosyanın adının parçalarının yerine geçer:

| Yazdığınız | Dönüştüğü |
|---|---|
| `!` | Uzantısız ad |
| `.!` | Noktasıyla birlikte uzantı |
| `!\` | Dosyanın dizini, `/` ile biten |
| `!/` | Dosyanın dizini, sondaki `/` olmadan |
| `!!` | Bir `!` |

Bunlardan hiçbirini içermeyen bir eylemin sonuna dosyanın adı eklenir: `cp`, `cp name` olur.

## Grup seçme

`Gray +` panelin bir [dosya maskesine](#dosya-maskeleri) uyan dosyalarını işaretler, `Gray -` ise işaretlerini kaldırır.
Bunlar *Panel* menüsündeki *Grup seç* ve *Grup seçimini kaldır* öğeleridir.

![Seç kutusu, bir dosya maskesi ve Maske dışındakiler seçeneğiyle](shots/select-group.svg)

*Maske dışındakiler* maskeyi tersine çevirir: uymadığı dosyalar işaretlenir ya da işaretleri kaldırılır.

## Sütun ayarları

`Alt+K` ya da *Panel > Sütun ayarları*, ayrıntılı görünümün her adın yanında ne göstereceğini seçer: *Boyut*,
*Öznitelikler*, *Bağlantılar*, *Sahip* ve *Tarih*.

![Sütun ayarları kutusu, Boyut ve Tarih işaretli](shots/columns-setup.svg)

- *Tamam* işaretli sütunları gösterir.
- *Kısa* yalnızca adları gösterir.
- *Tam*, *Bağlantılar* dışındaki her sütunu gösterir.

Yeni bir panelin başladığı sütunlar ayarların [Sütunlar](settings.md#sütunlar) sayfasındadır.

## Yinelenenleri bulma

*Panel > Yinelenenleri bul*, panelin dizini altında aynı içeriğe sahip dosyaları arar ve bir arama gibi panelde
listeler.

![Yinelenenleri bul kutusu: resimler için bir dosya maskesi, en küçük boyut ve Alt dizinlerde ara işaretli](shots/find-duplicates.svg)

- *Maske* hangi dosyaların karşılaştırılacağını seçer.
- *En küçük boyut* daha küçük dosyaları dışarıda bırakır.
- *Alt dizinlerde ara* alttaki dizinlere de bakar.

En çok yer harcayan gruplar önce gelir ve panel neye göre sıralanmış olursa olsun bir grubun dosyaları bir arada
kalır. Hiçbir şey işaretlenmez: istemediğiniz kopyaları işaretleyin ve `F8` ile silin. Sembolik bağlantılar atlanır
ve tek bir dosyanın sabit bağlantılı iki adı yineleme sayılmaz.

## Komut çıktısını panele alma

`Alt+Y` ya da *Panel > Komut çıktısını panele al*, panelin dizininde bir kabuk komutu çalıştırır ve yazdırdığı
dosyaları, her satırda bir dosya adı olmak üzere, panelin listesi olarak gösterir. "Hangi dosyalar?" sorusunu
yanıtlayan komutlar içindir:

![Komut çıktısını panele al kutusu, içine git ls-files --modified yazılmış](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

`|` ile başlayan bir komut satırı aynısını kutu olmadan yapar.

## Dizin geçmişi

`Alt+BkSp` ya da *Panel > Dizin geçmişi*, panellerin gittiği dizinleri, en sonuncusu önce olmak üzere listeler.
*Git* imlecin altındakini etkin panelde açar, *Kaydı sil* ise onu listeden kaldırır.

![Dizin geçmişi kutusu: en son ziyaret edilen önce olmak üzere yedi dizin ve Git, Kaydı sil ve İptal düğmeleri](shots/directory-history.svg)

## Bir dizini hatırlama

*Panel > Bu dizin için hatırla*, panelin şu anda gösterdiği sıralama düzenini, görünümü ve dosya maskesini saklar ve
bir panel o dizinde olduğunda bunları kullanır. *Alt dizinleri için de*, kendisi için ayrıca hatırlanmadıkça,
alttaki her dizini aynı şekilde gösterir.

*Hatırlanan dizinler* hatırlanan dizinleri gösterir. `Enter` birine gider, `Del` onu unutur.
