# rclone

Vtičnik rclone odpre na plošči katero koli oddaljeno shrambo, ki jo pozna `rclone` -- Google Drive, OneDrive,
Dropbox, Box, pCloud, Mega, Backblaze B2, strežnik WebDAV in še kakšnih sedemdeset drugih: po njih lahko brskate,
prikažete in urejate datoteke ter jih z `F5` kopirate noter in ven. Potrebuje ukaz `rclone`; brez njega je njegov
vnos siv.

## Odpiranje oddaljene shrambe

`Orodja > Povezava > Oddaljeno rclone...` (ali *Oddaljeno rclone* pod *Povezava* v seznamu `Alt+F1`/`Alt+F2`) odpre
upravitelja povezav, kot ga imajo drugi protokoli (stran *Povezave* v Pomoči). Pod vašimi shranjenimi povezavami
izpiše vsako oddaljeno shrambo, ki jo je nastavil `rclone config`, z njeno vrsto; izberite eno in pritisnite *Poveži*.
`Ctrl+R` znova prebere seznam.

- *Oddaljeno* je ime oddaljene shrambe, natanko tako, kot jo je poimenoval `rclone config`.
- *Mapa* je mesto, kjer se plošča začne; prazno pomeni koren shrambe.
- *Nastavi...* zažene `rclone config` v oknu, da shrambe nastavite, spremenite ali odstranite.

Šifrirana konfiguracija rclone enkrat vpraša za svoje geslo, ki ga je mogoče hraniti v zbirki ključev namizja.

Iz ukazne vrstice: `nav rclone://REMOTE/dir`.

## Kaj deluje

Izpis, prikaz, urejanje, kopiranje noter in ven, ustvarjanje map, preimenovanje in brisanje delujejo kot na disku,
kolikor storitev dopušča: shramba, ki mape ne zna preimenovati, jo skopira in izbriše izvirnik.
