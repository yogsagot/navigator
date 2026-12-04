# Kitos vietos nei diskas

Skydelis gali rodyti ne tik jūsų disko katalogus. Kad ir kur jis būtų, failai peržiūrimi, redaguojami, kopijuojami
ir šalinami tuo pačiu būdu.

## Archyvai

`Enter` ties archyvu, pavyzdžiui, zip ar tar failu, įeina į jį tarsi į katalogą. Failus iš jo ar į jį kopijuokite
`F5`. [Archyvai](archives.md) aprašo kūrimą ir išskleidimą.

## Serveriai, konteineriai ir įrenginiai

*Įrankiai > Ryšys* atveria skydelį kitame kompiuteryje ar paslaugoje. Kiekvienas punktas saugo jūsų užmegztų ryšių
sąrašą, kad galėtumėte prisijungti vėl; jo dėžę aprašo [Ryšiai](connections.md).

| Punktas | Ką pasiekia |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | Serverį per SSH |
| *FTP* | FTP ar FTPS serverį |
| *SMB* | „Windows“ bendrinamą išteklių |
| *S3* | S3 ar suderinamos paslaugos konteinerį (angl. bucket) |
| *Docker konteineris*, *Podman konteineris* | Veikiančio konteinerio failus |
| *Android įrenginys* | Telefoną ar planšetę per `adb` |
| *rclone nuotolinis* | Bet kurį `rclone` nustatytą nuotolinį išteklių, pavyzdžiui, Google Drive ar Dropbox |
| *GVfs/KIO ryšys* | Viską, ką pasiekia darbalaukis, pavyzdžiui, telefoną per MTP ar WebDAV serverį |

Punktas rodomas pilkas, kai neįdiegta jam reikalinga programa; jo paaiškinimas nurodo programą.

Adresą taip pat galite įvesti ten, kur prašoma katalogo, pavyzdžiui, `sftp://user@host/dir` ar
`smb://host/share`.

*Įrankiai > Nuotolinis apvalkalas* atveria apvalkalą serveryje, konteineryje ar įrenginyje. *Įrankiai >
Atsijungti*, `Alt+H`, užveria ryšį; jį rodęs skydelis grįžta į diską.

## Tomai

*Diskas > Tomai* išvardija diskus ir keičiamąsias laikmenas bei prijungia, atjungia ir išstumia jas.

![Langas Tomai: trys tomai su tipu, užpildymu, laisva vieta ir dydžiu](shots/volumes.svg)

### Disko atvaizdžiai

`Enter` ties disko atvaizdžiu, `.iso` ar `.img` failu, arba *Diskas > Prijungti atvaizdį*, kai žymeklis ties juo,
prijungia jį tik skaitymui ir atveria skydelyje. *Diskas > Atjungti atvaizdį*, atvaizdyje ar ties juo, vėl jį
atjungia ir grąžina jame buvusius skydelius į atvaizdžio failą. Tam reikia udisks2, kurį veikia daugelis
darbalaukių; parinktis *ENTER prijungia atvaizdžius* nustatymų puslapyje [Failų skydeliai](settings.md#failų-skydeliai)
išjungia `Enter` dalį.

## Šiukšlinė

![Šiukšlinė skydelyje: katalogas ir keturi pašalinti failai, o taip pat kur buvo failas po žymekliu ir kada jis pašalintas](shots/trash.svg)

`F8` perkelia disko failus į šiukšlinę, užuot juos pašalinęs, kai nustatymų puslapyje
[Failų skydeliai](settings.md#failų-skydeliai) pažymėta *F8 perkelia į šiukšlinę*. Tuomet dėžėje
[Šalinti](file-operations.md#šalinimas) pažymėta *Perkelti į šiukšlinę*; nuimkite žymę, jei failus reikia pašalinti
visam laikui. [Atšaukimas](file-operations.md#anuliavimas), `Ctrl+Z`, atšaukia paskutinį perkėlimą į šiukšlinę.

*Diskas > Šiukšlinė* arba dukart spustelėjus šiukšlinės piktogramą aktyviame skydelyje parodomi šiukšlinėje esantys
failai. Eilutė po skydeliu nurodo, iš kur atsirado failas po žymekliu ir kada jis pašalintas.

- *Failas > Atkurti iš šiukšlinės* grąžina pažymėtus failus ten, iš kur jie buvo.
- `F8` ten pašalina juos visam laikui.
- `F5` nukopijuoja juos, kaip iš bet kurio katalogo.

*Diskas > Ištuštinti šiukšlinę* visam laikui pašalina viską šiukšlinėje, prieš tai paklausęs.

## Žymelės

`Alt+F1` ir `Alt+F2` atveria žymėtų katalogų sąrašą kairiajam ir dešiniajam skydeliui, o `Alt+C` aktyviajam.
[Žymelės](bookmarks.md) aprašo sąrašo klavišus.
