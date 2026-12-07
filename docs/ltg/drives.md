# Vītys, kas nav disks

Paneļs var ruodeit vairuok nakai tikai jiusu diska direktorejis. Kur tys nabyutu, failus skota, redaktoj, kopej i dzēš tai pat.

## Arhivi

`Enter` iz arhiva, piemāram zip voi tar faila, īt tymā, kai direktorejā. Failus nu tuo voi tymā kopej ar `F5`. [Arhivi](archives.md) skarj izveidošonu i izvilkšonu.

## Serveri, konteineri i īreices

*Reiki > Savīnuojumi* attaisa paneli iz cyta datora voi pakolpuojuma. Kotrs īroksts tur sarokstu ar savīnuojumim, kuri jius asat izveidojuši, kab savīnuotūs atkol; tuo lūgu apraksta [Savīnuojumi](connections.md).

| Īroksts | Kū tys sasnādz |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | Serveri, lītojūt SSH |
| *FTP* | FTP voi FTPS serveri |
| *SMB* | Windows kūplītuošonys mapi |
| *S3* | S3 voi sadereiga pakolpuojuma kausu |
| *Docker konteiners*, *Podman konteiners* | Failus dorbuojūšā konteinerā |
| *Android īreice* | Tolruni voi planšeti, lītojūt `adb` |
| *rclone kruotuve* | Jebkaidu `rclone` īstatātū attuoli, piemāram Google Drive voi Dropbox |
| *GVfs/KIO savīnuojums* | Kū dorbavērsma var sasnēgt, piemāram tolruni pa MTP voi WebDAV serveri |

Īroksts ir pelēks, ja programa, kuras tam vajag, nav īinstaleita; jō īrīču padūmus nūsauc programu.

Var ari ītaipuot adresi tur, kur prosa direktoreju, piemāram `sftp://user@host/dir` voi `smb://host/share`.

*Reiki > Attuoluo čaula* attaisa čaulu iz servera, konteinerā voi iz īreices. *Reiki > Atvīnuot*, `Alt+H`, aizver savīnuojumu; paneļs, kas jū ruodēja, īt atpakaļ iz disku.

## Sējumi

*Disks > Sējumi* saroksta diskus i izjimamūs nesātuojus, i jūs montej, atmontej i izstumj.

![Lūgs Sējumi: trejis sējumi ar jūs tyupu, cik pylni i breivuo vīta i lelums](shots/volumes.svg)

### Diska attāli

`Enter` iz diska attāla, `.iso` voi `.img` faila, voi *Disks > Montēt attālu*, kod kursors ir iz tuo, montej jū tikai lasīšonai i attaisa panelī. *Disks > Atmontēt attālu*, pošā attālā voi iz tuo, atmontej jū atkol i atdūd paneļus, kas bejā tymā, iz attāla failu. Itam vajag udisks2, kū lītoj lelokuo daļa dorbavērsmu; *ENTER montej diska attālus* [Failu paneli](settings.md#failu-paneli) īstatejumu lopā izslāgs `Enter` daļu.

## Atkrytne

![Atkrytne panelī: direktoreja i četri faili, kas bejuši dzāsti, i kur tys, kas zam kursora, bejs i kod dzāsts](shots/trash.svg)

`F8` puorvītoj failus diskā iz Atkrytni, a na dzēš jūs, kod [Failu paneli](settings.md#failu-paneli) īstatejumu lopā ir atzeimāts *F8 puorvītoj iz atkrytni*. [Dzēšonys](file-operations.md#dzēšona) lūgā tod ir atzeimāts *Puorvītuot iz atkrytni*; nūjam atzeimi, kab dzāstu failus naatgrīžami. [Atsaukšona](file-operations.md#atsaukšona), `Ctrl+Z`, atdūd pādejū puorvītuošonu iz Atkrytni.

*Disks > Atkrytne*, voi dubultklikšķs iz atkrytnis, ruoda failus Atkrytnē aktivajā panelī. Rinda zam paneļa saka, nu kurīnes fails zam kursora ir i kod dzāsts.

- *Fails > Atjaunuot nu atkrytnis* īlīk atlaseitūs failus atpakaļ tur, nu kurīnes jī bejā.
- `F8` tur dzēš jūs naatgrīžami.
- `F5` kopej jūs uorā, kai nu jebkuras direktorejis.

*Disks > Iztukšuot atkrytni* dzēš vysu Atkrytnē naatgrīžami, pyrma tuo pajautojūt.

## Gruomotzeimis

`Alt+F1` i `Alt+F2` attaisa gruomotzeimōtū direktoreju sarokstu kreisajam i lobajam panelim, bet `Alt+C` aktivajam. [Gruomotzeimis](bookmarks.md) ir saroksta tausteni.
