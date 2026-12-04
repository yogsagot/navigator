# Arhiivid

Navigator näitab arhiivi kataloogina: `Enter` zip- või tar-failil läheb selle sisse ja selle faile saab vaadata ja
välja kopeerida nagu muidki. See leht räägib arhiivide avamisest, loomisest ja lahtipakkimisest.

## Arhiivi avamine

![Paneelis detailvaates avatud zip-fail: selle kataloogid ja failid koos suuruse, pakitud suuruse, pakkimismäära ja kuupäevaga ning kursori all oleva faili pakitud suurus ja pakkimismäär](shots/open-archive.svg)

`Enter` või `Ctrl+PgDn` arhiivil läheb selle sisse; `..` selle ülaosas toob tagasi välja. `Enter` tunneb arhiivi
ära selle nime järgi: `.zip`, `.tar.gz`, `.7z`, `.deb` ja muud sellised. *Fail > Arhiiv > Ava arhiiv* või `Ctrl+PgDn`
avab kursori all oleva faili arhiivina, olenemata selle nimest, ja nii saab vaadata staatilise teegi (`.a`) või
AppImage'i sisse, mida `Enter` hakkaks käivitama. Kui seadete lehel [Failipaneelid](settings.md#failipaneelid) on
märge *ENTER avab arhiivi* eemaldatud, teeb seda ainult `Ctrl+PgDn`.

Sees kopeerib `F5` faile välja. Kui vormingut saab muuta, kustutab `F8` faile ja faile saab ka sisse kopeerida.
Detailvaade näitab iga faili pakitud suurust ja seda, kui palju see kokku pakiti.

| Vorming | Mida see vajab | Kas saab muuta |
|---|---|---|
| ZIP, TAR ja TAR, mis on pakitud gzipi, bzip2 või xz-iga | Mitte midagi | Jah |
| Üksik fail, mis on pakitud gzipi, bzip2, xz või lzma-ga | Mitte midagi | Ainult see üks fail |
| TAR või üksik fail, mis on pakitud zstd-ga | Programm `zstd`, enne Python 3.14 | Jah; üksik fail, ainult see fail |
| 7Z | 7-Zip (`7z`, `7zz` või `7za`) | Jah |
| RAR | `unrar` või 7-Zipi `7z` või `7zz` | Ainult RARLABi programmiga `rar` |
| Debiani ja RPM-paketid, CPIO, staatilised teegid (`.a`) | Mitte midagi | Ei |
| SquashFS-kujutised ja AppImage'id | `unsquashfs` paketist squashfs-tools | Ei |

Kui programm puudub, ütleb `Enter`, millise paigaldada, selle asemel et faili käivitada. Parooliga arhiiv küsib
parooli.

## Arhiivi testimine

*Fail > Arhiiv > Testi arhiivi* arhiivi sees loeb valitud failid läbi ja kontrollib igaühte või kogu arhiivi, kui
kursor on märgil `..` ja midagi pole märgitud. Fail, mis kontrolli ei läbi, nimetatakse. *Ainult testimine* aknas
[Paki lahti](#failide-lahtipakkimine) teeb sama väljastpoolt.

## Arhiivi loomine

`Shift+F1` või *Fail > Arhiiv > Arhiivi loomine* pakib valiku uude arhiivi.

![Arhiivi loomise aken: arhiivi nimi, selle tüüp, pakkimine ja kolm valikut](shots/create-archive.svg)

- *Arhiveeri* on arhiivi nimi. Rida avaneb teise paneeli kataloogil; kataloogita nimi teeb arhiivi praegusesse
  kataloogi. *Puu* valib kataloogi puust. Kui arhiiv on juba olemas, küsitakse, kas sellele lisada või see asendada.
- *Arhiivi tüüp* valib vormingu. Nime lõpp järgib tüüpi ja lõpu kirjutamine valib tüübi. Tüüp, mis vajab teie
  paigaldamata programmi, on hallina ja nuppude kohal olev rida ütleb, millist.
- *Pakkimine* vahetab aja suuruse vastu, vahemikus *Puudub* kuni *Ultra*. Tasemed, mida vorming ei oma, on hallina;
  lihtsal TAR-il neid pole.
- *Parool* krüpteerib arhiivi. See on saadaval ZIP-i ja 7Z jaoks, kui 7-Zip on paigaldatud, ja RAR-i jaoks. Teil
  palutakse see teist korda sisestada.

Valikud:

- *Salvesta teed* säilitab iga faili kataloogid arhiivis, mitte ainult selle nime.
- *Teisalda failid* kustutab failid pärast seda, kui need on arhiivis.
- *Järgi linke* pakib selle, millele link osutab, mitte linki ennast.

## Failide lahtipakkimine

![Failide lahtipakkimise aken: kuhu lahti pakkida, märgitud Paki lahti teedega, Ainult testimine ning nupud OK, Loobu, Puu ja Abi](shots/extract.svg)

`Shift+F2` arhiivil või *Fail > Arhiiv > Paki arhiiv lahti* pakib selle lahti teie nimetatud kataloogi. Arhiivi sees
pakib *Paki lahti* valiku lahti.

- *Paki lahti teedega* loob arhiivi kataloogid. Ilma selleta läheb iga fail otse sihtkataloogi.
- *Ainult testimine* kontrollib arhiivi vigade suhtes ja ei kirjuta midagi.

*Puu* valib sihtkataloogi puust.
