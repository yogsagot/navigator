# Belgeler

Belgeler eklentisi, F3'ün kitapları, ofis belgelerini, not defterlerini, reStructuredText'i ve PDF'i okumasını sağlar.
Bunlar görüntüleyicinin *Biçimli görünüm* kipinde, bir HTML sayfası gibi düzenlenerek açılır: başlıklar, paragraflar,
listeler, kutu karakterleriyle çizilen tablolar ve izlenebilen bağlantılar. `Shift+F3` ya da `Görüntüle > Biçimli görünüm`
dosyanın kendi baytlarına geri döner.

| Dosyalar | Gösterilen |
|---|---|
| `.epub` | Bir EPUB kitabı: başlığı, ardından okuma sırasına göre her bölümü |
| `.docx`, `.docm`, `.dotx`, `.dotm` | Bir Word belgesi: başlıklar, numaralı ve madde işaretli listeler, tablolar, kalın ve italik yazı, bağlantılar, ardından dipnotlar ve son notlar |
| `.odt`, `.ott` | Bir OpenDocument metni: başlıklar, listeler, tablolar, bağlantılar, ardından notlar |
| `.ods`, `.ots` | Bir OpenDocument hesap tablosu: her sayfa bir başlık ve hücrelerinin gösterdiklerinden oluşan bir tablo; en çok 2000 satır ve 256 sütun |
| `.odp`, `.otp` | Bir OpenDocument sunusu: her slayt bir başlık ve metni |
| `.fb2`, `.fb2.zip` | Bir FictionBook kitabı: başlık, yazarlar, özet, ardından bölümleri, şiirleri ve epigrafları |
| `.ipynb` | Bir Jupyter not defteri: Markdown hücreleri, çekirdeğin dilinde renklendirilmiş her kod hücresi ve hücrenin yazdırdıkları |
| `.rst`, `.rest` | Bir reStructuredText sayfası: bölümler, listeler, tablolar, olduğu gibi gösterilen bloklar ve bağlantılar; docutils ile okunur |
| `.pdf` | Bir PDF'in metni, sayfa sayfa; pypdf ile okunur. Resimler atlanır ve `F7` bir PDF'in dosyanın içinde sıkıştırılmış olarak duran metnini bulmaz |

Bir kelime işlemcinin düzenlediği şeyler (yazı tipleri, sayfa sonları, resimler, sütunlar) gösterilmez; bir resim, varsa
açıklamasıyla köşeli parantez içinde gösterilir. 64 MiB'a kadar bir dosya açılır; yalnızca metni okunur.

Adının söylediği şey olmayan ya da hasarlı bir dosya, nedenini söyleyen bir sayfa olarak açılır. Şifrelenmiş bir belge
ya da parçaları dosyanın tuttuğundan çok daha fazlasına açılacak bir belge de öyle.

## Ayarlar

*Seçenekler > Ayarlar > Belgeler*, F3'ün reStructuredText ve PDF'i işleyip işlemeyeceğini ve her birinin hangi dosya
adlarını alacağını `;` ile ayrılmış maskeler olarak belirler. Kapatılan bir biçim, dosyanın kendi metni olarak açılır.
Değişiklikler F3'ün açtığı bir sonraki dosyadan itibaren geçerlidir.
