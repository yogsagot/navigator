# Diskden başga ýerler

Panel diňe diskiňiziň bukjalaryny däl, has köp zady görkezip biler. Nirede bolsa-da, faýllary şol bir usulda
görýärler, redaktirleýärler, göçürýärler we pozýarlar.

## Arhiwler

Arhiwde, mysal üçin zip ýa-da tar faýlda, `Enter` onuň içine bukja ýaly girýär. Ondan faýllary çykarmak ýa-da oňa
goşmak üçin `F5` ulanyň. [Arhiwler](archives.md) döretmek we çykarmak barada.

## Serwerler, konteýnerler we enjamlar

*Gurallar > Baglanyşyk* panelde başga maşyny ýa-da hyzmaty açýar. Her element ýene birikmek üçin etdigiňiz
birikmeleriň sanawyny saklaýar; onuň gutusy [Birikmeler](connections.md) sahypasynda beýan edilýär.

| Element | Nämä ýetýär |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | SSH arkaly serwere |
| *FTP* | FTP ýa-da FTPS serwerine |
| *SMB* | Windows paýlaşylan bukjasyna |
| *S3* | S3-däki ýa-da sazlaşykly hyzmatdaky bukete |
| *Docker konteýneri*, *Podman konteýneri* | Işleýän konteýneriň içindäki faýllara |
| *Android enjamy* | `adb` arkaly telefona ýa-da planşete |
| *rclone uzak ammary* | `rclone`-da sazlanan islendik uzak ammara, mysal üçin Google Drive ýa-da Dropbox |
| *GVfs/KIO baglanyşygy* | Iş stolunyň ýetip bilýän ähli zadyna, mysal üçin MTP arkaly telefona ýa-da WebDAV serwerine |

Element zerur programma gurlan bolmasa çal reňkde; onuň maslahaty programmanyň adyny aýdýar.

Bukja soralýan ýerinde salgy hem ýazyp bilersiňiz, mysal üçin `sftp://user@host/dir` ýa-da `smb://host/share`.

*Gurallar > Uzak gabyk* serwerde, konteýnerde ýa-da enjamda gabyk açýar. *Gurallar > Aýyrmak*, `Alt+H`,
birikmäni ýapýar; ony görkezýän panel diske yzyna gaýdýar.

## Göwrümler

*Disk > Göwrümler* disklary we çalyşylýan serişdeleri sanawlaýar we olary birikdirýär, aýyrýar we çykarýar.

![Göwrümler penjiresi: üç göwrüm, olaryň görnüşi, näçe doludygy, boş ýeri we ölçegi](shots/volumes.svg)

### Disk keşpleri

Disk keşbinde, `.iso` ýa-da `.img` faýlynda, `Enter`, ýa-da kursor onda wagty *Disk > Keşbi birikdirmek*, ony
diňe okamak üçin birikdirýär we panelde açýar. *Disk > Keşbi aýyrmak*, keşbiň içinde ýa-da onuň üstünde, ony
ýene aýyrýar we onuň içindäki panelleri keş faýla yzyna alyp gaýdýar. Bu köp iş stollarynda bar udisks2-ni talap
edýär; sazlamalaryň [Faýl panelleri](settings.md#faýl-panelleri) sahypasyndaky *ENTER keşpleri birikdirýär* `Enter`-iň
bu işini öçürýär.

## Sebet

![Panelde Sebet: bir bukja we pozulan dört faýl, we kursoryň astyndakynyň nireden gelendigi we haçan pozulandygy](shots/trash.svg)

Sazlamalaryň [Faýl panelleri](settings.md#faýl-panelleri) sahypasynda *F8 sebede süýşürýär* bellenen bolsa, `F8`
diskdäki faýllary pozman, Sebede süýşürýär. Şonda [Pozmak](file-operations.md#pozmak) gutusynda *Sebede
süýşürmek* bellenen bolýar; faýllary hemişelik pozmak üçin belligi aýyryň. [Yzyna almak](file-operations.md#yzyna-almak),
`Ctrl+Z`, Sebede soňky süýşürmäni yzyna alýar.

*Disk > Sebet*, ýa-da sebet nyşanyna goşa basyş, Sebetdäki faýllary işjeň panelde görkezýär. Paneliň aşagyndaky
setir kursoryň astyndaky faýlyň nireden gelendigini we haçan pozulandygyny aýdýar.

- *Faýl > Sebetden dikeltmek* saýlanan faýllary gelen ýerine yzyna goýýar.
- Şol ýerde `F8` olary hemişelik pozýar.
- `F5` olary islendik bukjadan ýaly göçürýär.

*Disk > Sebedi boşatmak* Sebetdäki hemme zady soradyp hemişelik pozýar.

## Bellikler

`Alt+F1` we `Alt+F2` çep we sag panel üçin bellik edilen bukjalaryň sanawyny açýar, `Alt+C` işjeň panel üçin.
Sanawyň düwmeleri [Bellikler](bookmarks.md) sahypasynda.
