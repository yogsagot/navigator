# Disk dışındaki yerler

Bir panel, diskinizdeki dizinlerden fazlasını gösterebilir. Nerede olursa olsun dosyalar aynı şekilde görüntülenir,
düzenlenir, kopyalanır ve silinir.

## Arşivler

Zip ya da tar dosyası gibi bir arşiv üzerinde `Enter`, sanki bir dizinmiş gibi içine girer. `F5` ile içinden dosya
kopyalayın ya da içine kopyalayın. Oluşturma ve çıkarma [Arşivler](archives.md) sayfasında anlatılır.

## Sunucular, kapsayıcılar ve aygıtlar

*Araçlar > Bağlantı*, başka bir makinede ya da hizmette bir panel açar. Her öğe, yeniden bağlanmak için kurduğunuz
bağlantıların bir listesini tutar; kutusunu [Bağlantılar](connections.md) anlatır.

| Öğe | Neye ulaşır |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | SSH üzerinden bir sunucu |
| *FTP* | Bir FTP ya da FTPS sunucusu |
| *SMB* | Bir Windows paylaşımı |
| *S3* | S3'te ya da uyumlu bir hizmette bir bucket |
| *Docker kapsayıcısı*, *Podman kapsayıcısı* | Çalışan bir kapsayıcının içindeki dosyalar |
| *Android aygıtı* | `adb` üzerinden bir telefon ya da tablet |
| *rclone uzak birimi* | `rclone`'da kurulmuş herhangi bir uzak birim, örneğin Google Drive ya da Dropbox |
| *GVfs/KIO bağlantısı* | Masaüstünün ulaşabildiği her şey, örneğin MTP üzerinden bir telefon ya da bir WebDAV sunucusu |

Gerektirdiği program kurulu olmadığında bir öğe soluk gösterilir; ipucu o programın adını verir.

Bir dizin istenen yere `sftp://user@host/dir` ya da `smb://host/share` gibi bir adres de yazabilirsiniz.

*Araçlar > Uzak kabuk* sunucuda, kapsayıcıda ya da aygıtta bir kabuk açar. *Araçlar > Bağlantıyı kes*, `Alt+H`,
bir bağlantıyı kapatır; onu gösteren bir panel diske geri döner.

## Birimler

*Disk > Birimler* diskleri ve çıkarılabilir ortamları listeler; onları bağlar, ayırır ve çıkarır.

![Birimler penceresi: türleri, doluluk oranları, boş alanları ve boyutlarıyla üç birim](shots/volumes.svg)

### Disk görüntüleri

Bir disk görüntüsü, yani bir `.iso` ya da `.img` dosyası üzerinde `Enter` ya da imleç onun üzerindeyken *Disk >
Kalıp bağla*, onu salt okunur olarak bağlar ve panelde açar. Görüntünün içinde ya da üzerindeyken *Disk > Kalıbı
ayır*, onu yeniden ayırır ve içinde olan panelleri görüntü dosyasına geri götürür. Bu, çoğu masaüstünün çalıştırdığı
udisks2'yi gerektirir; ayarların [Dosya panelleri](settings.md#dosya-panelleri) sayfasındaki *ENTER disk görüntüsü
bağlar*, `Enter` tuşunun bu işini kapatır.

## Çöp Kutusu

![Bir panelde Çöp Kutusu: silinmiş bir dizin ve dört dosya, ve imlecin altındakinin nereden geldiği ve ne zaman silindiği](shots/trash.svg)

Ayarların [Dosya panelleri](settings.md#dosya-panelleri) sayfasında *F8 çöpe taşır* işaretliyse, `F8` diskteki
dosyaları silmek yerine Çöp Kutusu'na taşır. Bu durumda [Silme](file-operations.md#silme) kutusunda *Çöp kutusuna
taşı* işaretli olur; dosyaları kalıcı olarak silmek için işareti kaldırın. [Geri alma](file-operations.md#geri-alma),
`Ctrl+Z`, Çöp Kutusu'na son taşımayı geri alır.

*Disk > Çöp kutusu* ya da çöp kutusu simgesine çift tıklama, Çöp Kutusu'ndaki dosyaları etkin panelde gösterir. Panelin
altındaki satır, imlecin altındaki dosyanın nereden geldiğini ve ne zaman silindiğini söyler.

- *Dosya > Çöpten geri al* seçili dosyaları geldikleri yere geri koyar.
- Orada `F8` onları kalıcı olarak siler.
- `F5`, herhangi bir dizinden olduğu gibi onları dışarı kopyalar.

*Disk > Çöpü boşalt*, sorduktan sonra Çöp Kutusu'ndaki her şeyi kalıcı olarak siler.

## Yer imleri

`Alt+F1` ve `Alt+F2` sol ve sağ panel için, `Alt+C` ise etkin panel için yer imine eklenmiş dizinlerin bir listesini
açar. Listenin tuşları [Yer imleri](bookmarks.md) sayfasındadır.
