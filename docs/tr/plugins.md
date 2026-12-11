# Eklentiler

Eklenti, Navigator'ın yazarlarından başka birinin yazdığı ve Navigator'ın başlarken yüklediği koddur. Bir eklenti
komutlar, menü öğeleri, pencereler, ayarlar, panel sütunları, bağlantılar ve arşiv biçimleri ekleyebilir ya da bir
işlemi reddedebilir (örneğin bir eklenti belirli dosyaların silinmesini engelleyebilir). Eklentiler, hiç eklentisi
olmayan DOS Navigator'ın bir parçası değildir.

**Bir eklenti sizin haklarınızla çalışır**: sizin okuyup değiştirebildiğiniz her şeyi okuyup değiştirebilir.
Eklentileri, eklentilerini birinin okuduğu katalogdan ya da güvendiğiniz kişilerden kurun.

Eklentilerdeki her değişiklik, Navigator bir sonraki açılışında geçerli olur. Navigator çalışırken hiçbir zaman bir
eklentiyi yüklemez ya da kaldırmaz.

## Eklentiler menülere nereye ekler

Eklentiler Navigator'ın menülerini uzatmaz. Bir oyun `≡ > Oyunlar` içindedir; bu, bir oyun eklentisi kurulunca
*Oyun* öğesinin yerini alır ve Navigator'ın kendi oyunu ilk sıradadır. Bir eklentinin başka bir menüye eklediği,
o menünün *Eklentiler* alt menüsündedir (`Araçlar > Eklentiler`, `Disk > Eklentiler`); tıpkı sağ tık menüsüne
eklediğinin de o menünün *Eklentiler* alt menüsünde olması gibi. Her biri yalnızca bir eklenti içine bir şey
koyduğunda görünür.

[Navigator'ın kendi eklentilerinden](#navigatorın-kendi-eklentileri) biri olmadan önce Navigator'ın parçası olan
bir özellik eski yerini korur: *Dosya > Projeler*, *Dosya > Kodlama > Şifreleme*, *Editör > Ayarlar > Yan önizleme*, *Editör > Dil sunucusu*, *Disk > Dizin boyutları* ve
*Araçlar > Bağlantı* ile *Araçlar > Uzak kabuk* öğeleri.

## Navigator'ın kendi eklentileri

Bu eklentileri de Navigator'ın yazarları yazar, ancak bunlar Navigator'ın paketlerinin parçası değildir: birini
[katalogdan](#katalog) ya da `nav plugin install ID` ile kurun. Kurulduktan sonra kılavuzu, Yardım içindekilerinin
sonunda *Eklentiler* altında listelenir.

| Eklenti | Ne ekler |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | FTP ve FTPS sunucuları, Windows ve Samba paylaşımları, Amazon S3 ve uyumlu depolama ile rclone'un her uzak deposu |
| `containers`, `k8s` | Docker ve Podman kapsayıcıları, adb üzerinden Android aygıtları, Kubernetes pod'ları |
| `documents` | `F3` ile sayfa olarak gösterilen reStructuredText, PDF, EPUB, Word, OpenDocument ve diğerleri |
| `encryption` | GnuPG ya da age ile *Dosya > Kodlama > Şifreleme* |
| `dirsizes` | *Disk > Dizin boyutları*: bir dizinin altında yeri neyin kapladığı |
| `preview` | *Editör > Ayarlar > Yan önizleme*: Markdown ya da HTML metni yanında işlenmiş göster |
| `lsp` | *Editör > Dil sunucusu*: Metni lsp.ini'nin onun için belirttiği dil sunucusunda aç |
| `api` | *Araçlar > Eklentiler > API istemcisi*: Bruno gibi gönderilen ve tutulan HTTP istekleri, ortamlar ve geçmişle; Postman, OpenAPI ve cURL içe aktarma |
| `irc` | *Araçlar > Eklentiler > IRC istemcisi*: mIRC gibi konuşulan IRC, her kanal ve özel sohbet için bir sekme, günlükler ve DCC dosya aktarımlarıyla |
| `projects` | *Dosya > Projeler*: düzenleyicinin yanında bir klasörün ağacı, dosyaları sekmelerde |
| `processes`, `services` | Süreç listesi ve sistem izleyicisi; sistemin hizmetleri |
| `git`, `vcs` | git'in günlüğü, commit'leri ve dalları; git, Mercurial, Subversion ve Jujutsu için durum harfleri |

Geri kalanları katalog listeler: yedekler, anlık görüntüler, kasalar, etiketler, fotoğraflar, müzik, PDF araçları,
bir müzik çalar, cron görevleri, web paylaşımı, bir asistan ve oyunlar.

## Eklentiler kutusu

`Seçenekler > Eklentiler` her eklentiyi sürümü ve durumuyla birlikte listeler:

| Durum | Anlamı |
|---|---|
| Çalışan | Yüklendi ve çalışıyor |
| Kapalı | Devre dışı; Navigator onu yüklemez |
| Başarısız | Yüklenirken ya da başlarken hata verdi ve dışarıda bırakıldı. Listenin altındaki satırlar önce nedenini söyler; [`Neden`](#bir-eklenti-başarısız-olduğunda) raporun tamamını gösterir |
| Bu Navigator için değil | Navigator'ın ya da eklenti arayüzünün başka bir sürümü için yazılmıştır ve yüklenmez |
| Sonraki açılışta açık, Sonraki açılışta kapalı, Sonraki açılışta yok, Sonraki açılışta *sürüm* | Navigator'ın yeniden başlamasını bekleyen bir değişiklik |

Listenin altındaki satırlar imlecin altındaki eklentiyle ilgilidir: başarısız olduysa ya da dışarıda bırakıldıysa
nedeni, sonra açıklaması, kategorisi ve etiketleri, sonra da nereden geldiği: Navigator tarafından kurulmuş, pip ile
kurulmuş ya da `navigator.ini` dosyasının yanındaki `plugins/` içinde bir dizin.

| Düğme | Ne yapar |
|---|---|
| Etkinleştir, Devre dışı | Eklentiyi bir sonraki açılıştan itibaren açar ya da kapatır. `navigator.ini` içine, `[plugins]` altına yazılır |
| Kaldır | Navigator'ın kurduğu bir eklentiyi kaldırır ve ayarlarını, veritabanındaki tablolarını ve dosyalarını da kaldırıp kaldırmayacağını sorar. pip ile kurulan bir eklenti pip ile kaldırılır; `plugins/` içindeki ise dizini silinerek |
| Kur | Bir dosyadan ya da adresten eklenti kurar (aşağıya bakın) |
| Katalog | [Kataloğu](#katalog) açar |
| Ayarlar | Çalışan ve böyle bir sayfası olan bir eklentinin `Seçenekler > Ayarlar` içindeki sayfasını açar |
| Neden | Başarısız olan ya da dışarıda bırakılan bir eklenti için: [nedeni](#bir-eklenti-başarısız-olduğunda), eksiksiz |
| Baştan başlat | Değişiklikler geçerli olsun diye Navigator'ı masaüstündeki pencereleri koruyarak yeniden başlatır. Kaydedilmemiş metinleri ve arka plandaki işleri, çıkışta olduğu gibi sorar |
| Kapat | Kutuyu kapatır. Düğmelerin yaptıkları korunur |

## Bir eklenti başarısız olduğunda

`Neden`, eklentinin başarısız olma nedenini ve altında, eklenti içe aktarılırken, kaydedilirken ya da başlatılırken
hata verdiğinde Navigator'ın `errors.log` dosyasına (veritabanının yanına) yazdığı raporu gösteren bir kutu açar:
hata ve geldiği kod satırları, son satır hatanın kendisi. `Kopyala`, nedeni ve raporu panoya koyar; böylece onları
eklentinin bakımını yapan kişiye gönderebilirsiniz. Kodundan hiçbiri çalışmadan dışarıda bırakılan bir eklentinin
(`plugin.toml` dosyası okunamadı ya da başka bir Navigator içindir) raporu yoktur: yalnızca nedeni vardır.

Sık rastlanan nedenler:

| Neden | Ne yapmalı |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | Eklentinin kurulu olmayan bir kitaplığa ihtiyacı var. Gerekenleri de kuran katalogdan yeniden kurun ya da kitaplığı kurun |
| `... is not an installed package` | Bir giriş noktası Python'un bulamadığı bir paketi adlandırıyor: pip ile kaldırılmış ama tamamen kaldırılmamış bir eklenti. pip ile yeniden kurun ya da kaldırın |
| `... has the id` | İki eklentinin id'si aynı; ilk bulunan yüklenir, diğeri dışarıda bırakılır |

## Katalog

`Katalog`, eklenti dizinini, yani Navigator'ın bakımcılarının okuduğu eklentilerin listesini okur ve onları ekranın
izin verdiği büyüklükte bir tabloda gösterir. Adında, açıklamasında ya da etiketlerinde yazılan her sözcük bulunan
eklentileri bırakmak için `Bul` alanına yazın (ya da doğrudan tabloda yazın). `Kategori` tek bir türden olanları
bırakır: dosyalar ve sürücüler, görüntüleyiciler ve belgeler, geliştirme, sistem, çoklu ortam, verimlilik, YZ,
oyunlar ya da hepsi. Her satır şunları gösterir:

| Sütun | Ne gösterir |
|---|---|
| Durum | *Kurulu*, *Güncelleme* (sizinkinden yeni bir sürüm çıktı), *Kullanılamaz* (hiçbir sürüm bu Navigator'a, Python'a ya da bilgisayara uymuyor) ya da hiçbir şey: kurulu değil |
| Eklenti, Ad | Eklentinin id'si ve adı |
| Kategori | Ne tür bir eklenti olduğu (yeterince geniş bir ekranda; yoksa tablonun altında gösterilir) |
| En yeni | Bu Navigator'a, Python'a ve bilgisayara uyan en yeni sürümü |
| Kurulu | Varsa, sizdeki sürüm |
| Açıklama | Ne yaptığı (yeterince geniş bir ekranda; yoksa tablonun altında gösterilir) |

Kurulu eklentiler listenin vurgu renginde, güncellemeler kalın, kullanılamayanlar soluk çizilir. Bir sütunun
başlığına tıklamak ona göre sıralar, yeniden tıklamak sırayı ters çevirir. Tablonun üstündeki satır listelenen
eklentileri, kaçının kurulu olduğunu ve kaçının güncellemesi olduğunu sayar. Tablonun altında imleçteki eklentinin
açıklaması, kategorisi ve etiketleri ile ondan neyin kurulu olduğu yer alır.

Yanındaki düğme ne yapacağını söyler: `Kur` en yeni uygun sürümü kurar, `Güncelle` sizin sürümünüzü onunla
değiştirir, en yenisine sahipseniz düğmede `Kurulu` yazar (ve hiçbir şey yapmaz). Bir satıra çift tıklamak ya da
üzerinde Enter'a basmak da aynısını yapar. Katalog açık kalır, satırı *Kurulu* olur; böylece sonraki eklentiye
geçebilirsiniz. Üstteki `Tümünü güncelle`, güncellemesi olan her eklentiyi bir ilerleme çubuğu altında birbiri
ardına günceller; `İptal`, kurulmakta olan eklenti bitince durur, başarısız olan bir eklenti ise sonunda belirtilir,
geri kalanlar yine de güncellenir. Kurulanlar Navigator'ın bir sonraki açılışından itibaren çalışır: kataloğu
kapatmak Eklentiler kutusuna döner, orada bunu `Baştan başlat` yapar.

Her eklenti ve ihtiyaç duyduğu her kitaplık indirilir ve dizinin verdiği sağlama toplamına göre denetlenir; farklı
olan bir dosya reddedilir. Dizin imzalıdır ve `gpg` kuruluysa Navigator imzayı denetler. Kataloğun altındaki satır
dizinin doğrulanmadığını söylüyorsa, Navigator onu denetleyememiştir ve güvenli bağlantıya ve sağlama toplamlarına
güvenir.

## Dosyadan kurmak

`Kur`, bir eklentinin wheel'ini (bir `.whl` dosyası), paketinin bir `.zip` dosyasını ya da bunlardan birinin
`https://` adresini ister. Bu yolla kurulan bir eklentiyi kimse incelememiştir, bu yüzden Navigator kurmadan önce
sorar.

## Komut satırından

`nav plugin` komutu aynısını Navigator'ı açmadan yapar:

```
nav plugin list                    her eklenti ve durumu
nav plugin search WORDS            katalogda bu sözcükleri içeren eklentiler (--category ID: tek türden)
nav plugin install NAME            katalogdan bir eklenti (tek bir sürüm için NAME==VERSION)
nav plugin install FILE.whl        bir dosyadan ya da https:// adresinden bir eklenti, sorduktan sonra
nav plugin update                  katalogdan kurulanların daha yeni sürümleri
nav plugin disable NAME            ve enable
nav plugin remove NAME             --purge ayarlarını, tablolarını ve dosyalarını da kaldırır
nav plugin info NAME               eklentinin kendisi hakkında söyledikleri ve nerede olduğu
```

`nav --no-plugins` Navigator'ı hiçbir eklenti olmadan başlatır; bir eklenti Navigator'ın çalışmasını engellediğinde
bu işe yarar.

## Eklentilerin tutulduğu yer

Navigator kurduğu eklentileri `~/.local/share/navigator/plugins/` içinde (`$XDG_DATA_HOME` ayarlıysa onun altında),
bir eklentinin kendi dosyalarını da `~/.local/share/navigator/plugin-data/` içinde tutar. Navigator başka bir
kullanıcının değiştirebileceği bir dizinden eklenti yüklemez. Bir eklentinin yardım sayfaları, bu yardımın
içindekiler sayfasında *Eklentiler* altında listelenir.
