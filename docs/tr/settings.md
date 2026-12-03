# Ayarlar

*Seçenekler > Ayarlar*, tüm ayarları on beş sayfada toplar. `Ctrl+PgUp` ve `Ctrl+PgDn` sayfa değiştirir;
*Seçenekler > Yapılandırma* ve *Seçenekler > Dosya yöneticisi* altındaki öğeler kutuyu kendi sayfasında açar.
Fareyi bir seçeneğin üzerinde bekletmek, ne işe yaradığını gösterir.

*Tamam* değişiklikleri hemen uygular ve `navigator.ini` dosyasına yazar. *İptal* onları atar.

![Ayarlar kutusu Onaylar sayfasında, sayfaların sekmeleri üstte](shots/settings.svg)

## Sistem

![Ayarlar kutusu Sistem sayfasında: seçenekler, geçici dizin, beklenmeyen bir hatada ne yapılacağı, takılma raporu ve root erişimi](shots/settings-system.svg)

- *Dahili editör* ve *Dahili görüntüleyici*: `F4` ve `F3`, Navigator'ın kendi düzenleyicisini ve görüntüleyicisini
  kullanır. Kapalıyken `$EDITOR` ve `$PAGER` içinde adı geçen programı çalıştırırlar.
- *Sistem panosunu kullan*: masaüstünün panosuna kopyalar ve oradan yapıştırır. Kapalıyken Navigator kendine ait bir
  pano tutar.
- *Gizli dosyaları göster*: yeni bir panel gizli dosyaları gösterir. `Ctrl+H` tek bir paneli değiştirir.
- *Kopyadan sonra sync*: kopyalanan her dosya, tamamlanmış sayılmadan önce diske yazılır.
- *Dahili terminal kullan*: `Ctrl+O` konsolu Navigator'ın içinde gösterir. Kapalıyken terminalin tamamını kabuğa
  bırakır.
- *Komut pencereleri büyük* ve *Komut pencereleri kipli*: kendi penceresinde çalıştırılan bir komutun nasıl
  açılacağı.
- *Geçici dizin*: geçici dosyaların gideceği yer. Boşsa `$TMPDIR` kullanılır.
- *Beklenmeyen hatalar*: beklenmeyen bir hata ya ayrıntılarıyla birlikte bir ileti gösterir ya da Navigator'dan
  çıkıp bunları yazdırır.
- *Takılmayı bildir*: Navigator yanıt vermeyi kaç saniye bırakabilir, sonra nedeni `errors.log` dosyasına yazılır.
- *Root erişimi*: izni reddedilen bir adımın root olarak nasıl yeniden yapılabileceği: `sudo` ile, `pkexec` ile ya
  da hiçbir zaman.
- *Boştayken root açık kalsın*: root erişiminin son kullanımından sonra kaç dakika açık kalacağı. Bkz.
  [Root olarak çalışmak](as-root.md).

## Başlangıç

![Ayarlar kutusu Başlangıç sayfasında: başlangıç ve kapanış seçenekleri](shots/settings-startup.svg)

- *Kullanıcı menüsünü çalıştır*: Navigator başladığında kullanıcı menüsü (`F2`) açılır.
- *Geçmişi temizle*: sabitlenmemiş geçmiş öğeleri her başlangıçta silinir.
- *Bir saat boşta kalınca çık*: bir saat boyunca hiçbir tuşa basılmaz ya da tıklanmazsa Navigator kapanır.
- *Masaüstünü otomatik kaydet*: çıkarken pencereler kaydedilir ve bir sonraki başlangıçta geri getirilir.
- *Dizini koru*: etkin panel, bir komuttan sonra ve geri yüklenen bir masaüstünde dizinini korur.

## Arayüz

![Ayarlar kutusu Arayüz sayfasında: ekran seçenekleri, geçmiş boyutu ve ipucu gecikmesi; dil, renkler, glifler, işaretler, yön, sekmeler ve pencere şeridi](shots/settings-interface.svg)

- *Saat*, *Menü çubuğunu gizle*, *Durum satırını gizle*: menü çubuğundaki saat, `F10` tuşuna kadar menü çubuğunun
  kendisi ve alt satırdaki tuş çubuğu.
- *ESC ile kullanıcı ekranı*: boş komut satırında `Esc`, bir sonraki tuşa kadar konsolu gösterir.
- *Komut satırını gizle* ve *Komut satırını otomatik gizle*: komut satırını her zaman ya da boşken gizler.
- *Blok Insert imleci*: komut satırında blok imleç.
- *Editör konumunu sakla* ve *Görüntüleyici konumunu sakla*: bir dosya, bırakıldığı pencerede ve yerde yeniden
  açılır.
- *Düzenleme geçmişi*, *Görüntüleme geçmişi*, *Dizin geçmişi*: `Alt+PgUp`, `Alt+PgDn` ve `Alt+Backspace` tuşlarının
  gösterdiği listeleri tutar.
- *Geçmiş boyutu*: her geçmiş listesinin kaç öğe tuttuğu.
- *İpucu gecikmesi (ms)*: bir ipucu görünmeden önce farenin ne kadar beklemesi gerektiği; hiç gösterilmemesi için 0.
- *Dil*: başlıkların ve iletilerin dili.
- *Renkler*: terminale kaç renk gönderileceği.
- *Glifler*: terminalin yazı tipinde hangi karakterlerin bulunduğunun varsayılacağı: düz ASCII, Unicode ya da bir
  Nerd Font'un simgeleri.
- *Diyalog arkasını soldur*: bir iletişim kutusunun arkasında kalanlar soluk çizilir.
- *İşaretler*: onay kutularının ve seçenek düğmelerinin nasıl çizileceği.
- *Metin yönü*: soldan sağa, sağdan sola ya da dilin okunduğu yönde.
- *Ayar sekmeleri*: bu kutunun sekmelerini nerede gösterdiği.
- *Pencere şeridi*: açık pencerelerin menü çubuğunda, numaralarıyla ya da başlıklarıyla listelenip
  listelenmeyeceği.

## Onaylar

Her kutu, Navigator'ın şu işlemlerden önce sormasını sağlar: tek bir dosyayı silmek, birkaçını silmek, boş olmayan
bir dizini silmek, salt okunur dosyaları silmek, bir kopyalamanın adını verdiği bir dizini oluşturmak, sürükle-bırak,
çıkmak, düzenleyicide kaydetmek, bir yer imini silmek ve komutu hâlâ çalışan bir komut penceresini kapatmak.

## Koruyucular

![Ayarlar kutusu Koruyucular sayfasında: seçili ve mevcut ekran koruyucular ve biri başlamadan önceki süre](shots/settings-savers.svg)

Hiçbir tuşa basılmadan ya da tıklanmadan bir süre geçince ekranı bir ekran koruyucu devralır.

- *Seçili koruyucu* listesindekiler sırayla çalışır. *Ekle* düğmesi *Mevcut koruyucular* listesinden birini içeri
  taşır, *Çıkar* düğmesi onu dışarı alır.
- *Saat*, ne kadar bekleneceğidir ya da *Hiçbir zaman*.
- *Koruyucuyu fareyle çağır*: işaretçiyi sağ üst köşeye götürmek bir koruyucuyu hemen başlatır; işaretçi sağ alt
  köşedeyken hiçbiri başlamaz.

## Ülke

![Ayarlar kutusu Ülke sayfasında: tarih biçimi, saat, haftanın ilk günü, takvim ve bir örnek](shots/settings-country.svg)

- *Tarih biçimi*: tarihlerin hangi sırayla yazılacağı ya da biçimi *Özel biçim* satırında açıkça yazılmış *Özel*
  seçeneği.
- *Saat*: 12 saatlik ya da 24 saatlik saat.
- *Hafta başı*: takvimlerde haftanın ilk günü.
- *Takvim sistemi* ve *Takvim görünümü*: Takvim penceresinin hangi takvimi gösterdiği ve onun Gregoryen takvimin
  yanında durup durmadığı.

*Örnek*, seçildiği gibi yazılmış bir tarih ve saat gösterir.

## Editör/Görüntüleyici

![Ayarlar kutusu Editör/Görüntüleyici sayfasında: düzenleyicinin seçenekleri, görüntüleyicininkiler, kenar boşlukları, sekme boyutu, satır sonu ve geri dönüş kodlaması](shots/settings-editor-viewer.svg)

Yeni bir düzenleyici ya da görüntüleyici penceresinin hangi ayarlarla başladığı. Düzenleyicinin seçeneklerinin
çoğu, tek bir pencere için o pencerenin *Seçenekler* menüsünden değiştirilebilir.

Düzenleyici seçenekleri:

- *Yedek dosya oluştur*: `F2` ile kaydetmek, eski dosyayı `NAME.bak` olarak saklar.
- *Backspace girinti azaltır*: baştaki boşluklarda `Backspace`, yukarıdaki bir satırın girintisine geri döner.
- *Otomatik parantez*: `(`, `{` ya da `[` yazmak eşini de yazar.
- *Otomatik girinti*: `Enter`, yeni satırı yukarıdaki satır gibi girintiler.
- *Otomatik kaydırma* ve *Kaydırırken hizala*: sağ kenarı aşan bir satır kaydırılır ve geride kalan satır kenara
  kadar genişletilir.
- *Dikey bloklar*: bloklar sütun olarak işaretlenir.
- *En iyi doldurma*: bir sekme durağına ulaşan boşluklar sekme olarak yazılır.
- *Satırı vurgula* ve *Sütunu vurgula*: imlecin satırı ve sütunu vurgulanır.
- *Kalıcı bloklar*: imleç hareket ettiğinde blok işaretli kalır. Bu kapalıyken *Blok üzerine yaz*: yazmak ve
  yapıştırmak bloğun yerine geçer.
- *Dosyayı kilitle*: düzenleyici, dosyası üzerinde diğer programların görebileceği bir kilit tutar.
- *Tab tuşu sekme ekler*: `Tab`, boşluklar yerine bir sekme karakteri ekler.
- *Satır numaraları*: satırlar sol tarafta numaralanır.
- *Dil sunucusu*: yeni bir düzenleyici, metnini `lsp.ini` dosyasının onun için adını verdiği
  [dil sunucusunda](editor.md#dil-sunucuları) açar. Bir program başlattığı için varsayılan olarak kapalıdır.
- *Seçenek şeridi*: alt çerçeve pencerenin seçeneklerini gösterir ve bir tıklama birini değiştirir.

Görüntüleyici seçenekleri: *Hex kipi* dosyaları onaltılık olarak açar, *Satırları kaydır* uzun satırları kaydırır ve
*Seçenek şeridi* düzenleyicininki gibidir.

- *Sol kenar*, *Sağ kenar*, *Paragraf*: [paragraf biçimlendirme](editor.md#kenar-boşlukları) için kenar boşlukları.
- *Sekme boyutu*: bir sekmenin genişliği.
- *Satır sonu (editör)*: yeni bir dosyaya verilen satır sonu.
- *Geri dönüş kodlaması*: bir dosya UTF-8 değilse düzenleyicinin onu hangi kodlamayla okuduğu.

## Görüntüleme türleri

![Ayarlar kutusu Görüntüleme türleri sayfasında: F3'ün özel olarak gösterdiği her dosya türü, onu açıp kapatan bir kutu ve dosya maskeleriyle](shots/settings-viewer-types.svg)

`F3` tuşunun hangi dosyaları metinlerinden farklı bir şey olarak gösterdiği: Markdown, reStructuredText ve HTML'yi
bir sayfa olarak, PDF'yi metni olarak, resimleri resim olarak, CSV ve TSV'yi bir tablo olarak ve yapılandırılmış
dosyaları (JSON, YAML, TOML, XML) bir ağaç olarak. Her birinin onu açan bir kutusu ve hangi dosyalara uygulandığını
söyleyen bir [dosya maskeleri](panels.md#dosya-maskeleri) satırı vardır. *SQLite veritabanları*, veritabanı olarak
açılacak dosyaların maskesidir.

## Dosya panelleri

![Ayarlar kutusu Dosya panelleri sayfasında: panellerin davranış ve görünüm seçenekleri, sağ düğme ve dizin ayarlarını hatırlama](shots/settings-file-manager.svg)

Davranış:

- *Otomatik dizin değiştir*: panel, yanındaki ağaçtaki imleci izler.
- *Sütunlardan sürükle-ve-bırak*: dosyalar fareyle bir panelden dışarı sürüklenebilir.
- *Kopyadan sonra bip*: bir kopyalama bittiğinde terminalin zili çalar.
- *ENTER arşivi açar*: bir arşiv üzerinde `Enter`, ona bir dizin gibi girer.
- *ENTER disk görüntüsü bağlar*: bir `.iso` ya da `.img` dosyası üzerinde `Enter`, onu bağlar ve açar.
- *SPACE seçimi değiştirir*, *DEL dosya siler*, *BS - üst dizine git*: komut satırı boşken bu tuşlar panelde
  çalışır.
- *←/→ tuşlarını kullan*: oklar, `Home` ve `End`, metin içeren bir komut satırını düzenler. Kapalıyken bunu
  `Shift` ile yaparlar.
- *Panelleri otomatik yenile*: bir panel, dizini diskte değiştiğinde onu yeniden okur.
- *F8 çöpe taşır*: `F8`, dosyaları silmek yerine Çöp Kutusu'na taşır.
- *Diğer dosyalar masaüstüne*: kendisi için bir program ayarlanmamış bir dosya üzerinde `Enter`, onu masaüstünün
  uygulamasında açar.
- *Son imleç konumuna dön*: bir dizine geri dönmek, imleci bırakıldığı yere koyar.
- *Miller sütun genişliği*: Miller görünümünde bir sütunun genişliği.

Görünüm:

- *Sütun başlıkları*: sütunların üzerinde bir başlık satırı.
- *Bilgi ayırıcı*: listenin altındaki toplamların üzerinde bir çizgi.
- *İşaret karakteri* ve *İşaret*: işaretli bir dosyanın bir simgeyle işaretlenmesi ve hangi simgeyle.
- *Bağlantı hedef satırı*: panelin altındaki bir satır, sembolik bir bağlantının nereyi gösterdiğini belirtir.
- *Seçenek bayrakları*: alt çerçeve panelin seçeneklerini gösterir ve bir tıklama birini değiştirir.
- *Git durumu*: bir git çalışma ağacında her dosyanın durumu ve başlıkta dal.

*Sağ düğme*, farenin sağ düğmesinin bir panelde ne yapacağını seçer: bağlam menüsünü açmak ya da dosyaları
işaretlemek. *Dizin ayarlarını hatırla*, hangi dizinlerin kendi sıralama düzenini, görünümünü, sütunlarını ve dosya
maskesini koruyacağını seçer.

## Bilgi paneli

![Ayarlar kutusu Bilgi paneli sayfasında: bilgi panelinin gösterdiği satırlar, hepsi işaretli](shots/settings-drive-info.svg)

Bilgi panelinin (`Ctrl+L`) hangi satırları gösterdiği: dizinin adı, toplamları, imlecin altındaki dosya, ortam
ayrıntıları, birimin boyutu, boş alanı ve etiketi, makinenin belleği ve dizinin bilgi dosyası.

## Panel varsayılanları

![Ayarlar kutusu Panel varsayılanları sayfasında: sıralama düzeni, listenin altındaki satırlar, sol panel ve panel kipi](shots/settings-panel-defaults.svg)

Yeni bir dosya yöneticisinin panellerinin nasıl başladığı.

- *Sıralama* ve *Ters sıra*: dosyaların listelendiği sıra.
- *Dizin boyutu*: her dizinin boyutu hesaplanır ve gösterilir.
- *Geçerli dosya*, *Seçili dosyalar*, *Toplamlar*, *Boş alan*: listenin altındaki satırlar.
- *Dosya vurgusu*: dosyalar türlerine göre renklendirilir.
- *Çalıştırılabilirler önce* ve *Arşivler önce*: bu dosyalar diğerlerinden önce listelenir.
- *Yeni yöneticide sol panel*: bir dosya paneli, bilgi paneli, bir ağaç ya da hiçbir şey.
- *Panel kipi*: basit, ayrıntılı ya da liste görünümü.

## Sütunlar

![Ayarlar kutusu Sütunlar sayfasında: disk, dosya araması ve arşiv için sütunlar](shots/settings-column-defaults.svg)

Bir panelin ayrıntılı görünümünde hangi sütunları gösterdiği, üç tür liste için ayrı ayrı ayarlanır. `Alt+K` bunları
tek bir panel için değiştirir; bkz. [Sütun ayarları](panels.md#sütun-ayarları).

- *Disk*: diskte ya da bir sunucuda bir dizin. Sütunlar *Boyut*, *Öznitelikler*, *Bağlantılar* (dosyanın kaç adı
  olduğu), *Sahip* ve *Tarih*'tir.
- *Arama*: [Dosya bul](panels.md#dosya-bulma) işleminin bir paneli doldurduğu liste. Aynı sütunlar.
- *Arşivler*: bir arşivin içi. *Asıl boyut*, *Sıkışık boyut*, *Oran* (ne kadar sıkıştırıldığı), *Öznitelikler*,
  *Sahip* ve *Tarih*.

## Vurgulama

![Ayarlar kutusu Vurgulama sayfasında: panellerin renklendirdiği beş grubun dosya maskeleri](shots/settings-highlight-groups.svg)

Panellerin renklendirdiği beş grubun [dosya maskeleri](panels.md#dosya-maskeleri): *Resimler*, *Ses ve video*,
*Belgeler*, *Kaynak kod* ve *Geçici dosyalar*. Bir grubun maskesine uyan bir dosya, panel için *Dosya vurgusu*
işaretli olduğu sürece o grubun renginde listelenir. Renklerin kendisi temaya aittir ve *Seçenekler > Renkler*
altında değiştirilir ([Renkler](customizing.md#renkler)).

Bu gruplar panellerdeki adları renklendirir; görüntüleyicide ve düzenleyicide bir dosyanın içindeki metnin hangi
renkleri alacağı `highlight.ini` dosyasında ayarlanır ([Sözdizimi vurgulama](editor.md#sözdizimi-vurgulama)).

## İletişim

![Ayarlar kutusu İletişim sayfasında: bağlantıların zamanlamaları, indirilen dosyalar, masaüstü tümleştirmesi, ssh seçenekleri ve bildirimler](shots/settings-remote.svg)

- *Bağlantıyı canlı tut: her*: bir sunucuya olan bağlantıyı açık tutmak için ne sıklıkla bir ileti gönderileceği.
- *Bağlanma zaman aşımı*: bir sunucunun yanıt vermesi için ne kadar bekleneceği.
- *Boştaki bağlantıyı kapat*: kullanılmayan bir bağlantının ne kadar açık kalacağı.
- *Değişiklik denetimi: her*: bir sunucudaki dizinin değişiklikler için ne sıklıkla denetleneceği.
- *Programın değiştirdiği dosya geri yüklenir*: böyle bir dosyanın yeniden yüklenip yüklenmeyeceği: sorduktan
  sonra, her zaman ya da hiçbir zaman.
- *Masaüstü tümleştirmesi*: birimler, bağlantılar ve dosya açma için hangi masaüstünün hizmetlerinin kullanılacağı.
- *Uzak kabuğun ssh seçenekleri*: her uzak kabuğun `ssh` komutuna eklenen sözcükler.
- *Uzun işlem gözetimsiz bitince bildir*: terminal arka plandayken uzun bir işlemin bittiğinin masaüstüne nasıl
  bildirileceği.

## Araçlar

![Ayarlar kutusu Araçlar sayfasında: age'in kimlik dosyaları ve süreç listesinin, hizmetlerin ve sistem monitörünün ne sıklıkla okuduğu](shots/settings-tools.svg)

- *Age kimlik dosyaları*: `age` programının şifre çözmek için kullandığı anahtar dosyaları.
- *Süreç listesi okuma: her*, *Hizmetler okuma: her*, *Sistem monitörü okuma: her*: bu pencerelerin ne sıklıkla
  yenileneceği.
- *Hizmet yöneticisi*: Hizmetler penceresinin hangi hizmet yöneticisiyle konuştuğu.
- *F3'te ilk günlük satırları*: `F3` tuşunun bir hizmetin günlüğünün ne kadarını açtığı.
