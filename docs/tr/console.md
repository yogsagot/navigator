# Komut satırı ve konsol

Panellerin altında bir komut satırı, pencerelerin arkasında da bir konsol bulunur: kabuğunuzun çalıştığı bir terminal.

## Komut satırı

Klavye bir paneldeyken yazdığınız her şey komut satırına gider. `Enter` onu kabukta, etkin panelin dizininde
çalıştırır ve çıktı konsolda görünür.

![Komut satırında yazılmış 'cat s' ve onu tamamlayan iki adın listesi](shots/completion.svg)

| Tuş | Ne yapar |
|---|---|
| `Enter` | Komutu çalıştırır |
| `Ctrl+Enter` | İmlecin altındaki dosyanın adını satıra koyar |
| `Ctrl+E`, `Ctrl+X` | Önceki ve sonraki komutu geri getirir |
| `Tab` | Satırda metin varken yazılmakta olan kelimeyi tamamlar |
| `Esc` | Satırı temizler |

Satırda metin varken `Left`, `Right`, `Home` ve `End` onu düzenler. Paneldeki bir program üzerinde `Enter` onu
çalıştırır.

Bir komuttan sonra paneller dizinlerini yeniden okur; komut dizin değiştirdiyse etkin panel kabuğu izler.

## Konsol

`Ctrl+O` pencereleri gizler ve konsolu gösterir; yeniden `Ctrl+O` onları geri getirir. Pencereler gizliyken tuşlar
kabuğa ya da onda çalışan programa gider.

![Konsol: kabuğun isteminde yazılmış iki komut, ls -l ve git status --short, çıktılarıyla birlikte, en altta komut satırı](shots/console.svg)

`Shift+PgUp` ve `Shift+PgDn` konsolun gösterdikleri arasında geriye doğru kaydırır; `Shift+Up` ve `Shift+Down`
birer satır kaydırır.

Konsolda bir program çalışırken `F1` ve `F10` dahil her tuş ona gider; önce programdan kendi yöntemiyle çıkın.

## Pencerede bir komut

Bir komut konsol yerine panellerin yanında kendi penceresinde çalışabilir. Komut satırına `&` ile başlayın ya da
`Enter` yerine `Shift+Enter` tuşuna basın.

![ssh backup@files.example.org başlıklı bir pencerede uzak kabuk: sunucunun karşılama metni ve çıktısıyla birlikte bir df komutu](shots/command-window.svg)

Penceredeki program, başka bir pencereyi öne getirenler dışında her tuşu alır. Program bittiğinde pencere
çıktısını korur ve başlığı programın nasıl bittiğini söyler; `Esc` ya da `Enter` pencereyi kapatır. Program
çalışırken pencereyi kapatmak programı sonlandırır.

*Araçlar > Uzak kabuk* böyle bir pencerede bir sunucuda, bir kapsayıcıda ya da bir aygıtta kabuk açar.

## Bir komut çalıştırmak

*Dosya > OS komutu çalıştır*, komut satırıyla aynı geçmişi paylaşan bir satırda bir komut ister.

- *Pencerede* komutu konsolda değil, kendi penceresinde çalıştırır.
- *Büyük* o pencereyi tüm masaüstünü kaplayacak biçimde açar.
- *Kipli* pencere kapanana kadar klavyeyi o pencerede tutar.

## Komut geçmişi

`Alt+F8` ya da *Araçlar > Komut geçmişi*, yazdığınız komutları en yenisi en sonda olacak biçimde listeler.

![Komut geçmişi kutusu: ilki saklanmış olarak işaretli altı komut ve Çalıştır, Yerleştir, Düzenle, Sil ve İptal düğmeleri](shots/command-history.svg)

- *Çalıştır* ya da `Enter` imlecin altındaki komutu çalıştırır.
- *Yerleştir* komutu çalıştırmadan komut satırına koyar.
- *Düzenle* komutu bir kutuda değiştirir; değiştirilen komut en yenisi olur.
- *Sil* ya da `Del` komutu geçmişten kaldırır.

Liste üzerinde yazdıklarınız listenin üstündeki *Filtre* satırına gider ve liste, büyük/küçük harf ayırmadan,
yalnızca metni içeren komutları gösterir; `Esc` satırı temizler, yanındaki *X* de temizler.

*Araçlar > Geçmişte bulanık arama*, `Alt+Shift+F8`, burada ve kabukta yazılan komutlarda `fzf` ile arar.

## Dosya geçmişleri

`Alt+PgDn` daha önce görüntülenen dosyaları, `Alt+PgUp` ise daha önce düzenlenen dosyaları listeler; bunlar
*Araçlar* menüsündeki *Görüntüleme geçmişi* ve *Düzenleme geçmişi*'dir. *Aç* imlecin altındaki dosyayı yeniden
açar, *Kaydı sil* ise onu listeden kaldırır.
