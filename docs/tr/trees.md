# Dizin ağaçları

Bir ağaç dizinleri, içlerindekiler altlarında içeriden girintili olarak gösterir.

| Tuş | Ne yapar |
|---|---|
| `Up`, `Down` | İmleci hareket ettirir |
| `Right` | Dizini açar ve içine girer |
| `Left` | İçinde bulunduğu dizine gider |
| `+`, `-` ya da `Space` | Dizini açar ya da kapatır |
| `*` | Her dizini açar |
| `Enter` | Dizini seçer |
| `Ctrl+S` | Arama: bir adın başını yazın; `/` bulunan dizinin içinde devam eder |

Bir ağaç, panel gösterdiğinde (`Ctrl+H`) gizli dizinleri gösterir.

## Panelin yanındaki ağaç

`Ctrl+T` etkin olmayan panelin yerine bir ağaç koyar. Ağaç etkin paneli izler, panel de ağacı izler: imleci ağaçta
bir dizinin üzerinde bekletmek o dizini panelde gösterir. Ayarların [Dosya panelleri](settings.md#dosya-panelleri)
sayfasında *Otomatik dizin değiştir* işaretli değilse, bunu yalnızca `Enter` yapar.

![Bir panelin yerinde dizin ağacı, altında dizinin yolu ve sayılmış dosyaları](shots/tree-panel.svg)

## Dizin değiştirme

`Alt+T`, etkin panelin dizinini seçmek için bir kutuda bir ağaç açar. *Yeni dizin* imlecin altında bir dizin
oluşturur, *Yeniden oku* ise ağacı yeniden okur.

![Dizin seç kutusu: solda imleci src üzerinde olan ağaç, sağda düğmeleri](shots/change-directory.svg)

## Ağaç penceresi

![Dizin ağacı penceresi: projenin dizinleri, src açık ve imlecin altında, altta içindeki dosyaların sayısı ve boyutları](shots/tree-window.svg)

*Disk > Dizin ağacı*, ağacı masaüstünde kendine ait bir pencerede açar; bu pencere siz başka yerde çalışırken açık
kalır. Bir dizin üzerinde `Enter`, etkin dosya yöneticisinin etkin panelini oraya gönderir. Pencerenin kendi *Ağaç*
menüsü vardır: *Yeniden oku* (`Ctrl+R`), *Hızlı arama* (`Ctrl+S`) ve *Kapat*; `Esc` de onu kapatır.

## Dizin boyutları

*Disk > Dizin boyutları*, etkin panelin dizinini ölçer ve içindekileri boyuta göre listeler; böylece yeri neyin
kapladığını görebilirsiniz.

![Dizin boyutları penceresi: her girdinin boyutu, bir çubuk olarak payı ve kaç girdi barındırdığı, en büyüğü önce](shots/directory-sizes.svg)

| Tuş | Ne yapar |
|---|---|
| `Enter`, `Right` | Bir dizine girer |
| `Backspace`, `Left` | Geri çıkar |
| `Ctrl+N`, `Ctrl+S`, `Ctrl+E` | Ada, boyuta, girdi sayısına göre sıralar; yeniden basmak sırayı tersine çevirir |
| `Ctrl+A` | İçeriğin boyutu ile diskte kaplanan yer arasında geçiş yapar |
| `F8`, `Del` | Bir paneldeki gibi siler |
| `Ctrl+R` | Yeniden ölçer |
