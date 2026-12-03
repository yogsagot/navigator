# Pencereler

Dosya yöneticileri, görüntüleyiciler, düzenleyiciler ve araçların her biri masaüstünde kendine ait bir pencerede
açılır. *Pencere* menüsü onları düzenler.

## Pencerelerle çalışma

| Tuş | Ne yapar |
|---|---|
| `F9` | Sonraki pencereye gider |
| `Shift+F9` | Önceki pencereye gider |
| `Alt+0` | Pencereleri listeler |
| `Alt+Z` | Pencereyi tüm masaüstüne büyütür ve geri getirir |
| `Ctrl+F5` | Pencereyi oklarla taşır ya da `Shift` ile oklarla boyutlandırır; `Enter` bırakır, `Esc` geri koyar |
| `Ctrl+F4` | Pencereyi kapatır |

*Pencere > Döşe* ve *Kademeli* tüm pencereleri bir kerede düzenler, *Tümünü kapat* ise hepsini kapatır. Fareyle,
bir pencereyi üst kenarından sürükleyin, sağ alt köşesinden boyutlandırın ve öne getirmek için bir pencereye
tıklayın.

Her pencerenin pencere listesinde gösterilen bir numarası vardır.

## Bir metnin iki görünümü

*Pencere > Yeni görünüm* ya da *Editör > Dosya > Yeni görünüm*, öndeki düzenleyicinin metni üzerinde ikinci bir
pencere açar. İkisi de aynı metni gösterir: birine yazdığınız ötekinde görünür, tek bir geri alma geçmişini ve tek
bir kaydetmeyi paylaşırlar. Her birinin kendi imleci, kaydırması ve bloğu vardır; böylece uzun bir dosyanın iki
yerinde aynı anda çalışabilirsiniz.

## Arka plandaki işlemler

Bir kopyalama, taşıma ya da silme, ilerleme kutusundaki *Arka plan* ile arka plana gönderilebilir. Bunun ardından
menü çubuğundaki bir yüzde ne kadar ilerlediğini, bir `?` ise bir yanıt beklediğini gösterir. *Pencere > Arka plan
işlemi* ya da yüzdeye bir tıklama, ilerleme kutusunu yeniden getirir; birden fazla işlem çalışıyorsa önce onları en
eskisi önce olmak üzere listeler ve imleç yanıt bekleyen birinin üzerinde durur.

## Masaüstünü kaydetme

*Seçenekler > Masaüstünü kaydet* açık pencereleri saklar: her dosya yöneticisini panellerinin dizinleri, görünümleri
ve sıralamasıyla, her düzenleyiciyi dosyası ve konumuyla, her görüntüleyiciyi dosyası ve konumuyla, her tabloyu
kaydıyla, ağaç penceresini, Birimler penceresini, hesap makinesini, takvimi ve her pencerenin durduğu yeri.
*Seçenekler > Masaüstünü yükle* şu an açık olan pencereleri kapatır ve saklananları geri koyar; ayarların
[Başlangıç](settings.md#başlangıç) sayfasında *Dizini koru* işaretli değilse etkin panel şu an bulunduğu dizinde
kalır. Orada *Masaüstünü otomatik kaydet* işaretliyse, masaüstü çıkarken kaydedilir ve bir sonraki başlangıçta geri
konur; [komut satırında](command-line.md) verilen dizinler kaydedilmiş olanlara üstün gelir.

## Pencere listesi

`Alt+0` ya da *Pencere > Liste*, açık pencereleri öndeki önce olmak üzere listeler.

![Dört pencereyi listeleyen Pencere yöneticisi kutusu: bir düzenleyici, bir görüntüleyici, hesap makinesi ve dosya yöneticisi](shots/window-list.svg)

- *Tamam* ya da `Enter`, imlecin altındaki pencereye gider.
- Bir rakam doğrudan o numaralı pencereye gider.
- *Kapat* imlecin altındaki pencereyi kapatır. Liste açık kalır, böylece birkaç pencere kapatabilirsiniz.
- *İptal* her şeyi olduğu gibi bırakır.

## Komut paleti

`Alt+Shift+P` ya da `≡` menüsündeki *Komut paleti*, bulunduğunuz yerde geçerli olan her komutu listeler: menülerin
öğeleri (aralarında etkin pencerenin kendi öğeleri de) ve yalnızca bir tuşun çalıştırdığı komutlar. Her biri
tuşuyla gösterilir, şu anda çalışamayan bir komut soluk gösterilir.

![İçine 'copy' yazılmış komut paleti ve eşleşen üç komut](shots/command-palette.svg)

Listeyi daraltmak için bir komutun birkaç harfini sırasıyla yazın. `Enter` imlecin altındaki komutu çalıştırır,
`Esc` listeyi kapatır.
