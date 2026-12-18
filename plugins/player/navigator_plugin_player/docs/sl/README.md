# Predvajalnik

Vtičnik player predvaja glasbo v ozadju, medtem ko delate: na plošči izberite skladbe ali cele mape in jih predvajajte,
majhno okno pa pokaže vrsto. Uporablja [mpv](https://mpv.io), ki mora biti nameščen (paket `mpv`); brez njega so
ukazi sivi in povedo, zakaj.

## Predvajanje

`Orodja > Vtičniki > Poslušanje glasbe` ali kontekstni meni (pod *Vtičniki*) zvočne datoteke ali mape:

| Ukaz | Kaj naredi |
|---|---|
| *Predvajaj izbrano* | Takoj predvaja izbrane datoteke (ali tisto pod kazalcem) namesto tistega, kar je bilo v vrsti |
| *Dodaj v vrsto* | Doda jih za tem, kar je v vrsti; če nič ne igra, jih predvaja |
| *Prikaži predvajalnik* | Odpre okno vrste |
| *Ustavi* | Ustavi predvajanje in izprazni vrsto |

Mapa se predvaja cela, z vsem, kar je v njej. Seznami predvajanja (`.m3u`, `.pls`, `.cue`) se predvajajo tako, kot so
sestavljeni.

## Okno Predvajalnik

Okno pokaže, kaj igra, kako daleč je, glasnost in vrsto (`▶` označuje skladbo, ki igra). Če ga zaprete, glasba igra
naprej; *Prikaži predvajalnik* ga znova odpre. Njegove tipke:

| Tipka | Kaj naredi |
|---|---|
| `Space` | Premor ali spet predvajanje |
| `Enter` | Predvaja skladbo pod kazalcem |
| `Ctrl+Right` / `Ctrl+Left` | Naslednja / prejšnja skladba |
| `Right` / `Left` | Preskok naprej / nazaj (za 5 sekund) |
| `Gray +` / `Gray -` | Glasneje / tiše |
| `Ins` | Doda izbor na plošči v vrsto |
| `Del` | Odstrani skladbo pod kazalcem iz vrste |

Isto je v meniju okna *Predvajalnik* in se da prevezati v `Možnosti > Konfiguracija > Bližnjice tipkovnice`.

## Ko se Navigator konča

Glasba se ustavi. Z izklopljenim `stop_on_exit` igra naprej in naslednji Navigator prevzame isto vrsto.

## Nastavitve

V `navigator.ini`, pod `[plugin_player]`:

| Nastavitev | Kaj naredi |
|---|---|
| `enter_plays` | `Enter` na zvočni datoteki jo predvaja namesto tega, kar pravi `extensions.ini` (na začetku izklopljeno) |
| `stop_on_exit` | Glasba se ustavi, ko se Navigator konča (na začetku vklopljeno) |
| `mpv_options` | S čim se zažene mpv (na začetku `--no-video`: samo zvok) |
| `seek_seconds` | Za koliko preskočita `Left` in `Right` (5) |
