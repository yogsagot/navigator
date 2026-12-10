# Görüntüleyici

`F3` imlecin altındaki dosyayı değiştirmeden gösterir. Dosya ne kadar büyük olursa olsun hemen açılır.

![Bir Python dosyasında görüntüleyici: metni renklendirilmiş, alt çerçevede dosyadaki konum](shots/viewer.svg)

## Tuşlar

| Tuş | Ne yapar |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Kaydırır |
| `F2` | Uzun satırları kaydırır ya da kaydırmayı bırakır |
| `F4` | Metin, hex ve döküm arasında geçiş yapar |
| `F5` | Bir adrese gider |
| `F6` | Karakter filtresini değiştirir |
| `F7` | Arar; `Shift+F7` yeniden arar, `Ctrl+F7` geriye doğru arar |
| `Shift+F3` | Markdown, HTML ya da benzeri bir dosyayı biçimlenmiş olarak veya kaynağı olarak gösterir |
| `Shift+F4` | Dosyayı düzenler |
| `Shift+F5` | Dosyayı başka bir adla kaydeder |
| `Shift+F6` | Metnin okunacağı kodlamayı seçer |
| `Ctrl+T` | Büyümekte olan bir dosyanın sonunu izler |
| `Ctrl+G` | Yalnızca bir metne uyan satırları gösterir |
| `Alt+PgDn` | Daha önce görüntülenen dosyaları listeler |
| `Esc`, `F3` | Görüntüleyiciyi kapatır |

![Aynı dosya hex kipinde: konum, baytlar ve karşılık geldikleri karakterler](shots/viewer-hex.svg)

Aynı komutlar, bir görüntüleyici açıkken menü çubuğunda bulunan *Görüntüle* menüsünde de vardır.

Hex kipinde baytları değiştirebilirsiniz: üzerlerine hex rakamları yazın ya da `Tab` tuşuna basıp karakter yazın.
`Shift+F2` değişiklikleri dosyaya yazar.

## Dosya açmak

| Tuş ya da öğe | Ne yapar |
|---|---|
| `F3`, *Dosya > Görüntüle > Olduğu gibi* | İmlecin altındaki dosyayı, aşağıda anlatıldığı gibi türüne en uygun biçimde gösterir |
| `Alt+F3`, *Dosya > Görüntüle > Diğer görüntüleyici* | Dosyayı Navigator'ın görüntüleyicisinde gösterir; hiçbir zaman tablo ya da arşiv olarak veya `viewers.ini`'deki programla göstermez |
| *Dosya > Görüntüle > Metin olarak*, *Hex olarak* | Görüntüleyiciyi metin ya da hex kipinde açar |
| *Dosya > Görüntüle > Veritabanı olarak* | Bir dBase ya da SQLite dosyasını, adı ne olursa olsun bir [tablo](#tablolar) olarak açar |
| *Dosya > Görüntüle > Tablo olarak* | Bir CSV ya da TSV dosyasını tablo olarak açar |
| *Dosya > Görüntüle > Aç* | Bir [dosya kutusunda](dialogs.md#dosya-seçme) seçtiğiniz dosyayı, dosya yöneticisine gerek kalmadan gösterir |
| `Alt+PgDn` | Daha önce görüntülenen dosyalar listesinden bir dosyayı gösterir |

`F3` bir dBase, SQLite ya da CSV dosyasını tablo olarak açar ve `Enter` gibi bir arşivin içine girer. Bunun
dışında, `viewers.ini` dosya için bir program belirtiyorsa dosyayı o program gösterir ([dosya
ilişkilendirmeleri](user-menu.md#dosya-ilişkilendirmeleri)); belirtmiyorsa Navigator'ın görüntüleyicisi gösterir.
Ayarların [Sistem](settings.md#sistem) sayfasında *Dahili görüntüleyici* işaretli değilse `F3`, `viewers.ini`'deki
programı, o da yoksa `$PAGER`'ı çalıştırır.

Bir dizin üzerinde `F3`, içindeki her şeyin boyutunu hesaplar.

## Özel olarak gösterilenler

Bazı dosyalar metinlerinden başka bir şey olarak gösterilir. `Shift+F3` ya da *Görüntüle > Biçimli görünüm*, bu
gösterim ile dosyanın kendi metni arasında geçiş yapar; alt çerçevedeki `{Markdown}` gibi bir işaret siz metni
görürken üstü çizili olur ve üzerine tıklamak da geçiş yapar.

![Sayfa olarak gösterilen bir Markdown dosyası: altı çizili bir başlık, bir paragraf, madde işaretli bir liste ve bir tablo, alt çerçevede {Markdown}](shots/markup-view.svg)

- **Markdown ve HTML** bir sayfa olarak gösterilir: başlıklar, listeler, tablolar, alıntılar ve kod
  blokları yerleştirilir, paragraflar pencerenin genişliğine göre akıtılır. Terminaliniz sayfadaki bir bağlantıyı
  açabilir. `F7` ile arama, dosyanın kendi metninde arar ve yeri sayfada gösterir.
- *documents* [eklentisiyle](plugins.md) **reStructuredText, EPUB, Word ve OpenDocument dosyaları** da bir sayfa olarak,
  **bir PDF** ise sayfa sayfa metni olarak gösterilir: içindeki resimler atlanır ve `F7`, dosyanın içinde
  paketlenmiş olan PDF metnini bulamaz.
- **ANSI sanatı** (`.ans`), bir DOS ekranının ya da bir BBS'in çizdiği gibi kendi renkleriyle çizilir: 437 kod
  sayfasının blokları ve çizgileri, on altı VGA rengi ve imleç hareketleri. `Shift+F3` bunun yerine kaçış kodlarını
  gösterir.
- **Bir resim**, resim çizebilen bir terminalde kitty'nin grafik protokolü ya da sixel üzerinden resim olarak çizilir.
  Çoğu resim türü Python paketi Pillow'u gerektirir (`pip install navigator-fm[images]`); o olmadan yalnızca
  kitty'de bir PNG çizilir. Başka yerlerde resmin baytları gösterilir. Terminale sormak ters giderse,
  [komut satırındaki](command-line.md#renkler-ve-karakterler) `--graphics` terminalin neler yapabildiğini söyler.
- **JSON, YAML, TOML, XML ve özellik listeleri** metin olarak açılır ve `Shift+F3` onları bir [veri
  ağacı](#veri-ağacı) olarak gösterir.
- **dBase, SQLite ve CSV dosyaları** kendi penceresinde kayıtlardan oluşan bir [tablo](#tablolar) olarak açılır.

4 MB'tan büyük bir dosya ya da 64 MB'tan büyük bir resim, metni olarak gösterilir.
[Görüntüleme türleri](settings.md#görüntüleme-türleri) ayarları hangi türlerin özel olarak, hangi dosya maskeleriyle
gösterileceğini belirler.

## Hızlı görünüm

`Ctrl+Q` imlecin altındaki dosyayı diğer panelin yerinde gösterir ve imleç hareket ettikçe onu izler. `Tab`
klavyeyi görünüme taşır; orada görüntüleyicinin tuşları çalışır.

![Sağ panelin yerinde hızlı görünüm: sol panelin imlecinin altındaki LICENSE dosyasının metni](shots/quick-view.svg)

## Arama

`F7` dosyada arar. `Shift+F7` yeniden arar, `Ctrl+F7` geriye doğru arar.

![Görüntüleyicinin Bul kutusu: metin, hex baytlar olarak aynı metin, seçenekler ve yön](shots/viewer-find.svg)

- *Aranan* aranacak metindir. *Hex* aynı aramanın hex rakamlarıyla bayt olarak yazılmış hâlidir; aradığınız şeye
  hangi satır uyuyorsa ona yazın.
- *Büyük/küçük duyarlı* büyük harfleri küçük harflerden ayırır.
- *Tam kelimeler* metnin daha uzun bir kelimenin parçası olduğu yerleri atlar.
- *Yön*: dosyanın sonuna doğru *İleri* ya da başına doğru *Geri*.

Büyük bir dosyada arama ilerlemesini gösterir; *Durdur*, `Esc` ya da `Enter` aramayı bitirir.

## Bir adrese gitmek

Hex kipinde `F5`, dosyada hex olarak yazılmış bir konum olan bir *Adres* sorar ve dosyayı oradan itibaren gösterir.

## Satırları filtrelemek

`Ctrl+G` ya da *Görüntüle > Satırları filtrele* yalnızca bir metni içeren satırları gösterir.

![Satırları filtrele kutusu: error metni ve Düzenli ifade, Büyük/küçük duyarlı ve Tersine çevir seçenekleri](shots/filter-lines.svg)

- *Düzenli ifade* metni bir düzenli ifade olarak alır.
- *Büyük/küçük duyarlı* büyük harfleri küçük harflerden ayırır.
- *Tersine çevir (uymayan satırlar)* metni içermeyen satırları gösterir.

## Veri ağacı

Bir JSON, YAML, TOML, XML ya da özellik listesi dosyasında `Shift+F3` verisini bir ağaç olarak gösterir; yeniden
`Shift+F3` metne geri döner. En alttaki satır, imlecin altındaki düğümün yoludur.

![Bir JSON dosyasının veri ağacı: anahtarları ve değerleri, açık panels ve servers dalları, en altta imlecin altındaki düğümün yolu .panels](shots/data-tree.svg)

| Tuş | Ne yapar |
|---|---|
| `F7` | Anahtarlarda ve değerlerde arar; `Shift+F7` yeniden arar |
| `Ctrl+S` | Yazdıkça bir anahtarı bulur |
| `Ctrl+Ins` | Düğümün yolunu panoya kopyalar |
| `Ctrl+Shift+C` | Düğümün değerini panoya kopyalar |
| `Shift+F4` | Dosyayı düzenler |
| `Esc` | Pencereyi kapatır |

*Veri* menüsünde aynı komutlar ve *Tümünü aç* bulunur.

## Tabloda arama

Tabloda `F7`, kayıtlarda bir metni arar. `Shift+F7` aramayı yineler.

- *Aranacak metin* aranacak metindir.
- *Büyük/küçük duyarlı* büyük harfleri küçük harflerden ayırır.
- *Kapsam*: *İmleç alanında* yalnızca imlecin bulunduğu sütuna, *Tüm alanlarda* her sütuna bakar.
- *Yön*: imleçten son kayda doğru *İleri*, ilk kayda doğru *Geri* ya da ilk kayıttan itibaren *Baştan*.

## Tablolar

Bir dBase, SQLite ya da CSV dosyası kayıtlardan oluşan bir tablo olarak açılır.

![Tablo olarak bir CSV dosyası: beş sütunlu bir başlık satırı ve sekiz kayıt, alt çerçevede 1/8](shots/table-view.svg)

- `F2` tablonun yapısını gösterir: alanlarını ve türlerini.
- Bir not (memo) alanında `F3` notun metnini bir kutuda gösterir; orada görüntüleyicinin tuşları çalışır.
- Bir SQLite dosyasında `F6` bir sorgu ister. Yalnızca okuyan bir sorgu çalıştırılır; dosya hiçbir zaman değiştirilmez.
- Bir CSV ya da TSV dosyasında `Shift+F6` dosyanın hücrelere nasıl bölüneceğini ayarlar: *Ayırıcı* (*Virgül*,
  *Noktalı virgül*, *Sekme*, *Dikey çizgi* ya da yanına yazılan karakterle *Diğer*), *İlk satır başlık* olup
  olmadığı ve *Kodlama*.
