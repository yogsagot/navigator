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
