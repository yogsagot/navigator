# Reproduktor

Dodatak player reproducira glazbu u pozadini dok radite: odaberite pjesme ili cijele mape na ploči i reproducirajte
ih, a mali prozor prikazuje red. Koristi [mpv](https://mpv.io), koji mora biti instaliran (paket `mpv`); bez njega su
naredbe zasivljene i to navode.

## Reprodukcija

`Alati > Dodaci > Red reprodukcije` ili izbornik desnog klika (pod *Dodaci*) na zvučnoj datoteci ili mapi:

| Naredba | Što radi |
|---|---|
| *Reproduciraj odabrano* | Odmah reproducira odabrane datoteke (ili onu pod pokazivačem), umjesto onoga što je bilo u redu |
| *Dodaj u red* | Dodaje ih iza onoga što je u redu; reproducira ih ako ništa ne svira |
| *Prikaži reproduktor* | Otvara prozor reda |
| *Zaustavi* | Zaustavlja reprodukciju i prazni red |

Mapa se reproducira cijela, sa svime što je u njoj. Popisi za reprodukciju (`.m3u`, `.pls`, `.cue`) reproduciraju se
kao popis kakav jesu.

## Prozor reproduktora

Prozor prikazuje što svira, dokle je stiglo, glasnoću i red (`▶` označava pjesmu koja svira). Kad se prozor zatvori,
glazba svira dalje; *Prikaži reproduktor* ponovno ga otvara. Njegove tipke:

| Tipka | Što radi |
|---|---|
| `Space` | Pauza ili ponovna reprodukcija |
| `Enter` | Reproducira pjesmu pod pokazivačem |
| `Ctrl+Right` / `Ctrl+Left` | Sljedeća / prethodna pjesma |
| `Right` / `Left` | Premotavanje naprijed / natrag (5 sekundi) |
| `Gray +` / `Gray -` | Glasnije / tiše |
| `Ins` | Dodaje odabir s ploče u red |
| `Del` | Uklanja pjesmu pod pokazivačem iz reda |

Iste su naredbe u izborniku *Reproduktor* prozora i mogu se ponovno dodijeliti u
`Mogućnosti > Konfiguracija > Prečaci tipkovnice`.

## Kad Navigator završi

Glazba se zaustavlja. Kad je `stop_on_exit` isključen, svira dalje, a sljedeći Navigator preuzima isti red.

## Postavke

U `navigator.ini`, pod `[plugin_player]`:

| Postavka | Što radi |
|---|---|
| `enter_plays` | `Enter` na zvučnoj datoteci reproducira je, umjesto onoga što kaže `extensions.ini` (u početku isključeno) |
| `stop_on_exit` | Glazba se zaustavlja kad Navigator završi (u početku uključeno) |
| `mpv_options` | S čime se pokreće mpv (u početku `--no-video`: samo zvuk) |
| `seek_seconds` | Koliko daleko premotavaju `Left` i `Right` (5) |
