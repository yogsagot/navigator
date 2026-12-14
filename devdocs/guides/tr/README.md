<!-- source: 224a1c60d88c -->
# Programlama kılavuzları

Her kılavuzda az düzyazı, bol kod vardır. İlk seferde onları sırayla okuyun: her biri öncekilerin üzerine kurulur.
Adlar [kütüphane başvurusuna](../../reference/README.md) bağlanır.

## navkit: uygulama çekirdeği

1. [Genel bakış](01-overview.md) -- üç katman, depo, ilk uygulama
2. [Olay döngüsü](02-event-loop.md) -- tek asyncio döngüsü, olay grupları, efektler, kareler, görevler ve iş parçacıkları
3. [Widget'lar](03-widgets.md) -- geometri, çizim, odak, girdi, widget ağacı ve yaşam döngüsü
4. [Reaktif değerler](04-reactive.md) -- `reactive`, `computed`, `effect` ve bağlamalar
5. [Olaylar, komutlar ve tuşlar](05-events-commands-keys.md) -- olay göndermek, komutlar, tuş tabloları, tuş çubuğu
6. [Stil sayfaları](06-stylesheets.md) -- `.nss`, basamaklama, parçalar ve stil özellikleri

## navml: işaretleme ve widget kütüphanesi

7. [`.nml` dili](07-nml-syntax.md) -- baştan sona bir belge
8. [Bileşenler](08-components.md) -- işaretleme ve Python yarıları, `navml build`, mixin'ler
9. [İletişim kutuları ve denetim öğeleri](09-dialogs-and-controls.md) -- bir iletişim kutusu kurmak, çalıştırmak, yanıtını okumak
10. [Pencereler ve menüler](10-windows-and-menus.md) -- masaüstü, pencereler, menü çubuğu, bağlam menüleri
11. [Python'dan widget'lar](11-widgets-from-python.md) -- kodda oluşturmak, değiştirmek, bağlamak, kaldırmak ve kapatmak
12. [Veritabanı](12-database.md) -- modeller, sorgular ve model belgeleri
13. [Çeviri ve sağdan sola metin](13-i18n.md) -- `tr`, kataloglar, metni bidi açısından güvenli biçimde çizmek

[Widget vitrini](widgets/README.md), paylaşılan her widget için bir sayfa içerir: bir resim, işaretleme, aynısı
Python'da, özellikleri ve tuşları.

## Navigator: dosya yöneticisi

14. [Navigator'ın içi](14-navigator-app.md) -- uygulama, paneller, komutlar, ayarlar, dosya işlemleri, sürücüler
15. [Eklenti yazmak](15-plugins.md) -- `plugin.toml` dosyasından kayıtlı bir komuta kadar bir eklenti
16. [Test](16-testing.md) -- bir uygulamayı ekransız (headless) çalıştırmak ve üzerinde doğrulama yapmak
17. [Düzenleyiciyi ve görüntüleyiciyi genişletmek](17-editor-extensions.md) -- düzenleyici uzantıları ve işaretleri,
    düzenleyici üzerindeki komutlar, metnin yanındaki bölmeler, F3 gibi görüntülemek
