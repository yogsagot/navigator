# Tuşlar ve renkler

## Tuş atamaları

*Seçenekler > Yapılandırma > Tuş atamaları*, hangi tuşun ne yaptığını değiştirir. Tuşlar, çalıştıkları her yer için
bir bölüm olmak üzere bölümler hâlinde listelenir: her yer, dosya yöneticisi, düzenleyici, görüntüleyici, iletişim
kutuları vb.

![Tuş atamaları kutusu: solda bölümler, birinin komutları tuşlarıyla ve sağda düğmeler](shots/key-bindings.svg)

Bir komut seçin ve onun için istediğiniz tuşa basın.

*Kaydet* tüm takımı bir dosyaya yazar, *Yükle* ise bir dosyayı okur. Navigator dört takımla gelir: kendi
varsayılanı ve WordStar, DOS Navigator 1.51 ve Emacs'e göre takımlar.

Atamalar yapılandırma dizinindeki `keybindings.ini` dosyasında tutulur. Listelerde ve metinde imleci hareket
ettiren tuşlar sabittir.

## Renkler

*Seçenekler > Renkler*, kullanılan temanın renklerini değiştirir.

![Renkler kutusu: Dosya paneli grubu seçili, öğeleri, yazı ve arka plan renkleri, öznitelikler ve bir metin örneği](shots/colors.svg)

- *Grup* ve *Öğe* neyin renklendirileceğini seçer.
- *Yazı* ve *Arka plan* on altı renk arasından seçer; yanlarındaki satırlar ad olarak ya da `#rrggbb` biçiminde
  herhangi bir rengi alır.
- Beş kutu kalın, soluk, italik, altı çizili ve ters görüntüyü ayarlar. `?` gösteren bir kutu, özniteliği öğenin
  devraldığı gibi bırakır.

Siz değiştirdikçe ekran da değişir. *Tamam* değişiklikleri bu tema için saklar; *İptal* her şeyi geri alır.

*Paleti sakla* renkleri size ait bir tema olarak kaydeder; bu temayı `--theme` ve *Paleti yükle* bulur. *Paleti
yükle* başka bir temanın renklerini alır.

Başka bir tema kullanmak için Navigator'ı `--theme NAME` ile başlatın; `--list-themes` temaların adlarını verir.
