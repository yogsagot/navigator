# Mängija

Plugin player mängib taustal muusikat, samal ajal kui te töötate: valige paneelil lood või terved kataloogid ja
esitage need, ning väike aken näitab järjekorda. See kasutab programmi [mpv](https://mpv.io), mis peab olema
paigaldatud (pakett `mpv`); ilma selleta on käsud hallid ja ütlevad seda.

## Esitamine

`Tööriistad > Pluginad > Esitusjärjekord` või helifaili või kataloogi paremklõpsumenüü (all *Pluginad*):

| Käsk | Mida see teeb |
|---|---|
| *Esita valitud* | Esitab valitud failid (või kursori all oleva) kohe, järjekorras olnu asemel |
| *Lisa järjekorda* | Lisab need järjekorras oleva järele; esitab need, kui midagi ei mängi |
| *Näita mängijat* | Avab järjekorra akna |
| *Peata* | Lõpetab esitamise ja tühjendab järjekorra |

Kataloog esitatakse tervikuna, koos kõigega, mis selles on. Esitusloendid (`.m3u`, `.pls`, `.cue`) esitatakse sellise
loendina, nagu need on.

## Mängija aken

Aken näitab, mis mängib, kui kaugel see on, helitugevust ja järjekorda (`▶` märgib mängivat lugu). Kui akna sulgete,
mängib muusika edasi; *Näita mängijat* avab selle uuesti. Selle klahvid:

| Klahv | Mida see teeb |
|---|---|
| `Space` | Paus või esituse jätkamine |
| `Enter` | Esitab kursori all oleva loo |
| `Ctrl+Right` / `Ctrl+Left` | Järgmine / eelmine lugu |
| `Right` / `Left` | Kerib edasi / tagasi (5 sekundit) |
| `Gray +` / `Gray -` | Helitugevus üles / alla |
| `Ins` | Lisab paneeli valiku järjekorda |
| `Del` | Eemaldab kursori all oleva loo järjekorrast |

Samad on akna menüüs *Mängija* ja neid saab ümber määrata menüüs `Valikud > Konfiguratsioon > Klahviseosed`.

## Kui Navigator suletakse

Muusika peatub. Kui `stop_on_exit` on väljas, mängib see edasi ja järgmine Navigator jätkab sama järjekorraga.

## Seaded

Failis `navigator.ini`, jaotises `[plugin_player]`:

| Seade | Mida see teeb |
|---|---|
| `enter_plays` | `Enter` helifailil esitab selle, selle asemel, mida ütleb `extensions.ini` (alguses väljas) |
| `stop_on_exit` | Muusika peatub, kui Navigator suletakse (alguses sees) |
| `mpv_options` | Millega mpv käivitatakse (alguses `--no-video`: ainult heli) |
| `seek_seconds` | Kui kaugele `Left` ja `Right` kerivad (5) |
