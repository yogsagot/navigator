# Sildid

Siltide plugin laseb teil failidele ja kataloogidele panna silte omaenda sõnadega („töö“, „arved“, „lugeda“) ja neid sildi järgi uuesti üles leida. Sildid on samad, mida kasutab KDE Dolphin: neid hoitakse iga faili juures selle laiendatud atribuudis `user.xdg.tags`, nii et Navigatoris pandud silt on näha Dolphinis ja vastupidi, ning need liiguvad failiga kaasa, kui fail kopeeritakse või teisaldatakse sama liiki kettale.

## Siltide nägemine

- Sildiga nime järel on paneelides `•`.
- Dialoogis *Veergude seadistus* (`Alt+K`) on detailse vaate jaoks veerg *Sildid*, alguses välja lülitatud, mis loetleb iga faili sildid.
- `Alt+B` (järjestus) pakub valikut *siltide järgi*: esmalt sildiga failid, rühmitatuna siltide järgi, viimasena sildita failid.

## Failide sildistamine

Märkige failid (või viige kursor ühele neist) ja valige `Tööriistad > Pluginad > Sildid (märksõnad) > Sildista...` või paneeli paremklõpsumenüüst *Sildid...* (all *Pluginad*). Dialoog näitab silte, mis on kõigil failidel ühised, komadega eraldatult. Muutke neid ja vajutage `Enter`:

- lisatud silt lisatakse igale märgitud failile;
- eemaldatud silt võetakse igalt märgitud faililt ära;
- iga faili muud sildid jäävad puutumata.

Rea tühjendamine võtab ühised sildid ära. Silt ei tohi sisaldada koma.

Sildid kirjutatakse samamoodi nagu failiatribuudid (`Alt+E`), nii et teie faile kaitsev plugin võib selle keelata, ja kus teil õigusi napib, pakutakse valikut *Rootina*. `Fail > Võta tagasi` (`Ctrl+Z`) taastab sildid sellistena, nagu need olid.

## Otsimine sildi järgi

`Tööriistad > Pluginad > Sildid (märksõnad) > Otsi sildi järgi...` küsib silti ja loetleb kõik paneeli kataloogi all olevad failid ja kataloogid, millel see silt on, suur- ja väiketähti eristamata (`Red` leiab `red`). Loend on otsinguloend: töötage failidega nagu igas paneelis ning `..` viib teid tagasi.

## Kus sildid töötavad

Ainult selle arvuti kettal olevatel failidel ja ainult seal, kus failisüsteem hoiab laiendatud atribuute. Linuxi tavalised failisüsteemid seda teevad (ext4, Btrfs, XFS ja uuemate tuumade puhul ka tmpfs); FAT- ja exFAT-kettad ei tee, ega ka mõned võrgujaod. Seal asuval failil lihtsalt pole silte. Arhiividel ja kaugpaneelidel pole neid samuti.
