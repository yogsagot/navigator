# Düzenleyici

`F4`, imlecin altındaki dosyayı düzenleyicide açar. Her komut, bir düzenleyici açıkken menü çubuğunda bulunan
*Editör* menüsünde de vardır.

![Bir Python dosyasında düzenleyici: renklendirilmiş metin ve alt çerçevede satır, sütun, satır sonu ve kodlama](shots/editor.svg)

## Tuşlar

| Tuş | Ne yapar |
|---|---|
| `F2` | Kaydeder |
| `Shift+F2` | Başka bir adla kaydeder |
| `Ctrl+F4` | Düzenleyiciyi kapatır; metin değiştiyse önce sorar |
| `Alt+Backspace` | Geri alır |
| `Alt+Shift+Backspace` | Yineler |
| `Ctrl+Y` | Satırı siler |
| `Ctrl+Backspace` | Soldaki sözcüğü siler |
| `Ctrl+N` | Satır ekler |
| `F7`, `Ctrl+F7` | [Bul ve değiştir](#bul-ve-değiştir) |
| `Alt+G` | [Bir satıra git](#bir-satıra-git) |
| `Alt+PgUp` | Daha önce düzenlenen dosyaları listeler |

## Dosya açma

| Tuş ya da öğe | Neyi açar |
|---|---|
| `F4` | İmlecin altındaki dosyayı |
| `Alt+F4`, `Ctrl+K`, *Dosya > Düzenle > Diğer editör* | İmlecin altındaki dosyayı diğer düzenleyicide: aşağıya bakın |
| `Shift+F4`, *Dosya > Düzenle > Yeni dosya düzenle* | Bir [dosya kutusunda](dialogs.md#dosya-seçme) adını verdiğiniz dosyayı. Henüz var olmayan bir ad, kaydettiğinizde oluşturulur |
| *Dosya > Düzenle > Aç* | Dosya yöneticisine gerek kalmadan bir dosya kutusunda seçtiğiniz dosyayı. Henüz var olmayan bir ad, kaydettiğinizde oluşturulur |
| `Alt+PgUp` | Daha önce düzenlenen dosyalar listesinden bir dosyayı |

`F4` Navigator'ın düzenleyicisini, *Diğer editör* ise başka bir programı kullanır: `editors.ini`'nin o dosya için
belirttiği programı ([dosya ilişkilendirmeleri](user-menu.md#dosya-ilişkilendirmeleri)), yoksa terminalde kurulu
düzenleyicilerin (`vim` ya da `nano` gibi) bir listesini; seçtiğiniz kendi penceresinde çalışır. Ayarların
[Sistem](settings.md#sistem) sayfasında *Dahili editör* işaretli değilse iki tuş yer değiştirir: `F4`,
`editors.ini`'nin programını, o yoksa `$EDITOR`'ü çalıştırır; *Diğer editör* ise Navigator'ın düzenleyicisini
kullanır. `Ctrl+K`, birçok pencere yöneticisi `Alt+F4` ile terminali kapattığı için vardır.

Bir dizin üzerinde `F4`, onun [dosya özniteliklerini](file-operations.md#dosya-öznitelikleri) açar.

Daha önce düzenlenmiş bir dosya, bıraktığınız yerde açılır.

## Bloklar ve pano

Blok işaretlemek için imleci hareket ettirirken `Shift`'i basılı tutun ya da fareyle sürükleyin.

| Tuş | Ne yapar |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Bloğu kopyalar |
| `Shift+Del`, `Ctrl+X` | Bloğu keser |
| `Shift+Ins`, `Ctrl+V` | Yapıştırır |
| `Ctrl+Del` | Bloğu siler |
| `Alt+Shift+I`, `Alt+Shift+O` | Bloğu içeri ve dışarı girintiler |
| `Alt+Shift+U`, `Alt+Shift+L` | Bloğu büyük harfe, küçük harfe çevirir |
| `Alt+T` | Bloğun satırlarını sıralar |
| `Alt+H` | Bloğu gizler ya da gösterir |

[Kopyalama ve yapıştırma](clipboard.md), kopyalama ve yapıştırma tuşlarından hangisinin hangi terminalde çalıştığını
açıklar.

*Seçenekler* alt menüsü, otomatik girintileme, satır numaraları ve sözdizimi vurgulama gibi bu pencerenin
davranışlarını açıp kapatır. Yeni bir düzenleyicinin neyle başlayacağı ayarların
[Editör/Görüntüleyici](settings.md#editörgörüntüleyici) sayfasında belirlenir.

## Bul ve değiştir

`F7` metin bulur, `Ctrl+F7` onu değiştirir. `Shift+F7` son aramayı, değiştirme dahil, yineler.

Kutu, aradığınız şeye dair bir tahminle açılır: tek satırdaysa işaretli metin, değilse imlecin altındaki sözcük.

![Düzenleyicinin Değiştir kutusu: bulunacak metin, yeni metin, seçenekler, yön, kapsam ve başlangıç](shots/editor-replace.svg)

- *Aranan metin*, aranacak metindir. Satırda `Down`, önceki aramaların geçmişini açar.
- *Yeni metin*, değiştirirken onun yerine konacak olandır.

### Seçenekler

- *Büyük/küçük harf*, büyük harfleri küçüklerden ayırır.
- *Yalnızca tam kelimeler*, daha uzun bir sözcüğün parçası olan eşleşmeyi atlar.
- *Değiştirirken sor*, her değiştirmeden önce sorar: *Evet*, *Hayır*, bu ve sonraki her biri için *Tümü* ya da
  *İptal*.

### Nerede aranacağı

- *Yön*: metnin sonuna doğru *İleri* ya da başına doğru *Geri*.
- *Kapsam*: *Tüm metin* metnin tamamında, *Seçili metin* yalnızca işaretli blokta arar.
- *Başlangıç*: *Baştan* kapsamın başından, *İmleçten* imleçten başlar.

### Değiştirme

*Tamam* ilk eşleşmeyi değiştirir. *Tümünü değiştir* her birini değiştirir ve kaç tanesinin değiştirildiğini söyler.
Her değiştirme ayrı ayrı geri alınabilir.

### Arama çubuğu

`Ctrl+F` ve `Ctrl+R`, kutu yerine düzenleyici penceresinin içinde bir çubuk açar. Siz yazdıkça bulur, ekrandaki her
eşleşmeyi vurgular ve düzenli ifadeyle arayabilir.

## Bir satıra git

![Satırına son yazılan sayı olan 120'nin girildiği Satıra git kutusu](shots/go-to-line.svg)

`Alt+G` bir satır numarası sorar ve imleci o satıra koyar. Satırlar 1'den sayılır. Kutu, en son yazdığınız sayıyla
açılır.

## Kenar boşlukları

![Kenar boşlukları kutusu: sol kenar 0, sağ kenar 72 ve paragraf girintisi 4](shots/margins.svg)

*Editör > Paragraf > Kenar boşlukları*, paragraf biçimlendirmenin arasında çalıştığı üç sayıyı ayarlar. Bunlar
yalnızca bu düzenleyici penceresi için geçerlidir; başlangıç değerleri düzenleyici ayarlarından gelir.

- *Sol kenar*, her satırın başladığı sütundur.
- *Sağ kenar*, bir satırın ulaşabileceği son sütundur.
- *Paragraf*, bir paragrafın ilk satırının başladığı sütundur.

Bir paragrafı biçimlendirmek için onu blok olarak işaretleyin ve iki yana yaslamak için `Alt+J`'ye, sol kenara
dayamak için `Alt+L`'ye, sağ kenara dayamak için `Alt+R`'ye ya da ortalamak için `Alt+C`'ye basın. Bloğun tamamı tek
bir paragraf olarak ele alınır.

## Sözdizimi vurgulama

Düzenleyici ve görüntüleyici; bir programın, bir web sayfasının, bir yapılandırma dosyasının ve daha birçoklarının
metnini her parçanın ne olduğuna göre renklendirir. Bir dosyanın hangi renklendirmeyi alacağına `highlight.ini`
içinde adına göre, bilinen bir uzantısı olmayan bir betik içinse `#!/bin/sh` gibi ilk satırına göre karar verilir:
*Seçenekler > Vurgu dosyası* bu dosyayı düzenleyicide açar.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Her bölüm bir [dosya maskesidir](panels.md#dosya-maskeleri). Dosyayla eşleşen ve bir `lexer` belirten ilk bölüm dili
  seçer; hiçbir bölümün almadığı bir dosyanın tahmini Pygments'e bırakılır.
- `lexer`, dili Pygments'in adlandırdığı gibi belirtir (`python3 -m pygments -L lexers` bunları listeler). `none`
  hiçbir şeyi renklendirmez; `auto`, Pygments'in addan ve içerikten tahmin etmesini sağlar.
- Bir bölüm, o dosyalar için düzenleyicinin seçeneklerini de `navigator.ini`'nin `[editor]` bölümündeki adlarıyla
  ayarlayabilir: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`, `right_margin`,
  `line_ending` ve diğerleri. Her biri, onu ayarlayan ilk eşleşen bölümden gelir. Dosyanın kendi yorumları hepsini
  listeler. Daha önce düzenlenmiş bir dosya, bırakıldığı seçenekleri korur.

Tek bir pencere için *Editör > Dosya türü* (`Ctrl+Shift+H`) başka bir dil seçer, *Editör > Seçenekler > Sözdizimi
vurgulama* ise renklendirmeyi kapatıp açar. Renkler temanındır.

## Yan önizleme

*Editör > Seçenekler > Yan önizleme* (`Ctrl+Shift+P` ya da alt çerçevedeki `‖`), bir Markdown ya da HTML dosyasını
metninin sağında, `F3`'ün [biçimlendirme görünümünün](viewer.md#özel-olarak-gösterilenler) gösterdiği gibi işlenmiş
olarak gösterir ve yazdıklarınızla güncel tutar. İşlenmiş taraf metni izler: üst kısmı, metnin ekrandaki ilk
satırının bulunduğu bölümdür. Taraflardan birini genişletmek için aradaki çizgiyi sürükleyin; çift tıklama onları
yeniden eşit böler. Diğer dosyalar için öğe soluktur. Bir dosya, bölünme bıraktığınız gibi yeniden açılır.

![Bir Markdown dosyasında düzenleyici: solda metin, sağda aynı notların işlenmiş hâli](shots/editor-preview.svg)

## Dil sunucuları

Dil sunucusu, tek bir dili -- Python, C, Rust, Go, TypeScript ve diğerleri -- anlayan ve bir metin yazılırken onda
neyin yanlış olduğunu söyleyen bir programdır. *Editör > Seçenekler > Dil sunucusu* açıkken düzenleyici metni o tür
dosyanın sunucusunda açar, yazdıklarınızı ona gönderir ve sunucunun bildirdiklerinin altını çizer. *Satır
numaraları* açıkken numaranın yanındaki bir işaret satırın durumunu gösterir: bir hata, bir uyarı ya da bir not.

Sunucu metindeki adları da bilir: her birinin nerede tanımlandığını, nerede kullanıldığını ve ne olduğunu.

| Tuş | Ne yapar |
|---|---|
| `Alt+Down` | Sonraki soruna gider, sondan başa döner; iletisi geçerken gösterilir |
| `Alt+Up` | Bir öncekine gider |
| `F12` | İmleçteki adın tanımlandığı yere gider, başka bir dosyadaysa onu açar -- bir projede, projenin penceresindeki bir sekmede; birkaç yer varsa bir kutuda sunulur |
| `Shift+F12` | İmleçteki adın kullanıldığı her yeri bir kutuda gösterir; birini seçince oraya gider |
| `Ctrl+Alt+Left` | Son `F12`'nin ya da başvurunun alındığı yere geri döner; yeniden basınca bir öncekine |
| `Ctrl+Shift+I` | Sunucunun imleçteki ad hakkında söylediklerini -- türünü, belgelerini -- bir sonraki tuşa kadar yanında gösterir |
| `Ctrl+Space` | İmlece gelebilecek adları altında bir kutuda gösterir; yazmak listeyi daraltır, `Enter` seçileni başlanmış adın yerine koyar. Tek bir tane varsa hemen yerine konur |
| `Ctrl+Shift+Space` | İmlecin içinde bulunduğu çağrıyı gösterir: parametrelerini, yazılmakta olanı ayrı tutarak |
| `Ctrl+Alt+L` | Metni sunucunun yaptığı gibi düzenler: girintiler, boşluklar, satır sonları. İşaretli bir blok varsa, sunucu yapabiliyorsa yalnızca onun satırlarını |
| `Shift+F6` | İmleçteki adı yeniden adlandırır: yeni adı sorar, sonra kullanıldığı her yerde değiştirir |
| `Alt+Enter` | Sunucunun burada yapmayı önerdiklerini -- imlecin altındaki sorunu düzeltmek, içe aktarmaları toparlamak -- bir kutuda gösterir; yapmak için birini seçin |

Bunların değiştirdiği her şey düzenleyicide değiştirilir, asla doğrudan diskte değil: değişikliğin ulaştığı ve açık
olmayan bir dosya kendi penceresinde açılır, metni değiştirilir ve kaydedilmeden bırakılır; böylece ona bakıp
kaydedebilir -- ya da orada, her dosya için bir adımda, geri alabilirsiniz. İçe aktarma gerektiren bir tamamlama onu
da aynı geri alma adımında getirir.

Bunların bir kısmı siz yazarken kendiliğinden gelir: bir `.` sonrasında adlar kutusu açılır, bir `(` sonrasında
çağrının parametreleri imlecin yanında görünür ve siz virgülleri yazdıkça birinden diğerine sizi izler -- hangi
karakterlerin bunu yaptığı sunucunun tercihidir.

Hepsi *Editör > Dil sunucusu* içinde ve metinde sağ tıklandığında *Dil sunucusu araçları* içinde bulunur; ayrıca
her sorunu, birini seçebileceğiniz bir kutuda listeleyen *Sorunlar* (`Ctrl+Alt+P`) da oradadır. Farenin altı çizili
bir sözcüğün üzerinde durması da iletisini gösterir. `Ctrl+Shift+I` ve `Ctrl+Shift+Space` Navigator'a yalnızca kitty
klavye protokolünü konuşan bir terminalde ulaşır; başka yerlerde menüyü kullanın.

Seçenek yeni bir düzenleyici için kapalıdır; *Seçenekler > Yapılandırma > Editör/Görüntüleyici* içindeki *Dil
sunucusu* onu hepsi için açar. Hangi dosya için hangi sunucunun çalışacağını, `navigator.ini`'nin yanındaki ve
*Seçenekler > Dil sunucuları dosyası* ile açılan `lsp.ini` belirler:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Her bölüm bir [dosya maskesidir](panels.md#dosya-maskeleri); dosyayla eşleşen ilk bölüm sunucuyu seçer.
- `command`, sunucunun komut satırıdır. Boş ya da `none`, o dosyalar için sunucu olmadığı anlamına gelir.
- `language`, dilin sunucuların bildiği adıdır.
- `roots`, bir projenin en üst klasörünü belirleyen dosyaları ya da klasörleri adlandırır; bunlar dosyanın
  klasöründen yukarı doğru aranır. Bir sunucu her proje için bir kez başlatılır, içindeki her dosya tarafından
  paylaşılır ve son dosyası kapatıldıktan bir dakika sonra durdurulur.

Dosya alışılmış sunucuları listeler: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` ve `jdtls`. Bunlar Navigator'ın parçası değildir: istediklerinizi
kurun. Kurulu olmayan bir sunucu, bir dosya onu ilk istediğinde bir kez bildirilir. Bir sunucuda yalnızca diskteki
dosyalar açılır; uzak bir sürücüdeki ya da bir arşivdeki dosya eskisi gibi düzenlenir.

## Projeler

![Bir proje: solda klasörünün ağacı, sekmelerde iki dosya ve ikincisinin metni](shots/project.svg)

*Dosya > Projeler > Aç*, bir [ağaçtan](trees.md#dizin-değiştirme) bir klasör seçer ve onu proje olarak açar: solda
klasörün dosyalarını bir ağaçta, metnin üstünde de her açık dosya için bir sekme gösteren bir düzenleyici penceresi.
Klasör diskte ya da bir panelin ulaştığı herhangi bir yerde, örneğin bir SFTP sunucusunda, bir arşivde ya da bir
kapsayıcıda olabilir; başka bir sürücüdeki dosya, `F4`'ün orada yaptığı gibi getirilir ve kaydettiğinizde yerine
konur.

| Tuş ya da fare | Ne yapar |
|---|---|
| Ağaçta bir dosya üzerinde `Enter` ya da çift tıklama | Onu bir sekmede açar ya da sekmesini öne getirir |
| Bir dizin üzerinde `Enter`, `+`, `-` | Dalı açar ya da kapatır |
| `Alt+F1` | Ağaç ile metin arasında geçiş yapar |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Sonraki sekme, bir önceki |
| Bir sekmeye tıklama | Dosyasını gösterir |
| Bir sekmenin `×` işaretine tıklama | Onu kapatır; metin değiştiyse önce sorar |
| Bir sekmeyi sürükleme | Onu şerit boyunca taşır |
| Bir sekmeye sağ tıklama | *Kapat*, *Tümünü kapat*, *Diğerlerini kapat* |
| Ağaç ile metin arasındaki çizgiyi sürükleme | Ağacı genişletir ya da daraltır; çift tıklama eski hâline getirir |
| Ağaçta `Ctrl+R`, `Ctrl+H` | Ağacı yeniden okur; nokta dosyalarını gösterir ya da gizler |

Her sekme kendi imlecini, bloğunu, işaretçilerini ve geri alma geçmişini tutar; `F2`, arama ve *Editör* menüsü
gösterilen sekme üzerinde çalışır. `Ctrl+F2` değişmiş her sekmeyi kaydeder. Pencereyi kapatmak, değişmiş her dosyayı
sırayla sorar.

*Dosya > Projeler > Liste*, daha önce açılan projeleri en yeniden başlayarak, daha önce düzenlenen dosyalar
listesinin yaptığı gibi listeler (`Space` birini sabitler, `Delete` onu unutur). Bir proje, bıraktığınız gibi yeniden
açılır: sekmeleri, gösterilen sekme, her dosyanın konumu, ağacın genişliği ve açık dalları. Açılan son beş proje,
`1`'den `5`'e kadar numaralanmış olarak *Projeler* menüsünün kendisinin sonunda da listelenir.
