# Mesta, ki niso disk

Plošča lahko prikaže več kot mape vašega diska. Kjer koli je, se datoteke pregledujejo, urejajo, kopirajo in
brišejo na enak način.

## Arhivi

`Enter` na arhivu, na primer datoteki zip ali tar, vstopi vanj, kot da bi bil mapa. Datoteke iz njega ali vanj
kopirajte z `F5`. [Arhivi](archives.md) opisujejo ustvarjanje in razširjanje.

## Strežniki, vsebniki in naprave

*Orodja > Povezava* odpre ploščo na drugem računalniku ali storitvi. Vsak vnos hrani seznam povezav, ki ste jih
naredili, da se lahko znova povežete; njegovo okno opisujejo [Povezave](connections.md).

| Vnos | Kaj doseže |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | Strežnik prek SSH |
| *FTP* | Strežnik FTP ali FTPS |
| *SMB* | Skupna raba Windows |
| *S3* | Vedro v S3 ali združljivi storitvi |
| *Vsebnik Docker*, *Vsebnik Podman* | Datoteke v delujočem vsebniku |
| *Naprava Android* | Telefon ali tablični računalnik prek `adb` |
| *Oddaljeno rclone* | Vsak oddaljeni vir, nastavljen v `rclone`, na primer Google Drive ali Dropbox |
| *Povezava GVfs/KIO* | Karkoli, kar doseže namizje, na primer telefon prek MTP ali strežnik WebDAV |

Vnos je zatemnjen, kadar program, ki ga potrebuje, ni nameščen; njegov namig imenuje program.

Naslov lahko vtipkate tudi tam, kjer se zahteva mapa, na primer `sftp://user@host/dir` ali
`smb://host/share`.

*Orodja > Oddaljena lupina* odpre lupino na strežniku, v vsebniku ali na napravi. *Orodja > Prekini povezavo*,
`Alt+H`, zapre povezavo; plošča, ki jo je prikazovala, se vrne na disk.

## Nosilci

*Disk > Nosilci* našteje diske in izmenljive nosilce ter jih priklaplja, odklaplja in izvrže.

![Okno Nosilci: trije nosilci z vrsto, zasedenostjo, prostim prostorom in velikostjo](shots/volumes.svg)

### Diskovne slike

`Enter` na diskovni sliki, datoteki `.iso` ali `.img`, ali *Disk > Priklopi sliko* s kazalcem na njej jo priklopi
samo za branje in odpre v plošči. *Disk > Odklopi sliko*, v sliki ali na njej, jo spet odklopi in plošči, ki sta
bili v njej, vrne na datoteko slike. Za to je potreben udisks2, ki ga poganja večina namizij; *ENTER priklopi
slike diska* na strani [Plošči datotek](settings.md#plošči-datotek) v nastavitvah izklopi delovanje tipke `Enter`.

## Koš

![Koš v plošči: mapa in štiri izbrisane datoteke ter od kod je datoteka pod kazalcem in kdaj je bila izbrisana](shots/trash.svg)

`F8` premakne datoteke na disku v Koš namesto brisanja, če je na strani [Plošči datotek](settings.md#plošči-datotek)
v nastavitvah označeno *F8 premakne v koš*. Okno [Brisanje](file-operations.md#brisanje) ima potem označeno
*Premakni v koš*; odznačite ga, da datoteke izbrišete za vedno. [Razveljavitev](file-operations.md#razveljavi),
`Ctrl+Z`, vrne zadnji premik v Koš.

*Disk > Koš* ali dvoklik na koš pokaže datoteke v Košu v aktivni plošči. Vrstica pod ploščo pove, od kod je
datoteka pod kazalcem in kdaj je bila izbrisana.

- *Datoteka > Obnovi iz koša* vrne izbrane datoteke tja, od koder so prišle.
- `F8` tam jih izbriše za vedno.
- `F5` jih kopira ven, kot iz katere koli mape.

*Disk > Izprazni koš* po vprašanju za vedno izbriše vse v Košu.

## Zaznamki

`Alt+F1` in `Alt+F2` odpreta seznam zaznamovanih map za levo in desno ploščo, `Alt+C` pa za aktivno.
[Zaznamki](bookmarks.md) imajo tipke seznama.
