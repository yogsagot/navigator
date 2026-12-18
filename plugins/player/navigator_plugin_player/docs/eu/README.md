# Erreproduzigailua

player osagarriak musika jotzen du atzeko planoan lan egiten duzun bitartean: hautatu abestiak edo direktorio osoak
panel batean eta jo itzazu, eta leiho txiki batek ilara erakusten du. [mpv](https://mpv.io) erabiltzen du, eta
instalatuta egon behar du (`mpv` paketea); hura gabe komandoak grisez agertzen dira eta hala esaten dute.

## Erreprodukzioa

`Tresnak > Osagarriak > Jotze-ilara`, edo soinu-fitxategi baten edo direktorio baten eskuineko klikeko menua
(*Osagarriak* azpian):

| Komandoa | Zer egiten du |
|---|---|
| *Jo hautatuak* | Hautatutako fitxategiak (edo kurtsorearen azpikoa) orain jotzen ditu, ilaran zegoenaren ordez |
| *Gehitu ilarara* | Ilaran dagoenaren ondoren gehitzen ditu; ezer jotzen ari ez bada, jo egiten ditu |
| *Erakutsi erreproduzigailua* | Ilararen leihoa irekitzen du |
| *Gelditu* | Erreprodukzioa gelditzen du eta ilara husten du |

Direktorio bat osorik jotzen da, barruan duen guztiarekin. Erreprodukzio-zerrendak (`.m3u`, `.pls`, `.cue`) diren
zerrenda gisa jotzen dira.

## Erreproduzigailuaren leihoa

Leihoak erakusten du zer jotzen ari den, zenbat aurreratu den, bolumena eta ilara (`▶` ikurrak jotzen ari den pista
markatzen du). Leihoa itxita ere musikak jotzen jarraitzen du; *Erakutsi erreproduzigailua* aukerak berriro irekitzen
du. Haren teklak:

| Tekla | Zer egiten duen |
|---|---|
| `Space` | Pausatu, edo berriro jo |
| `Enter` | Kurtsorearen azpiko pista jo |
| `Ctrl+Right` / `Ctrl+Left` | Hurrengo / aurreko pista |
| `Right` / `Left` | Aurrera / atzera egin (5 segundo) |
| `Gray +` / `Gray -` | Bolumena igo / jaitsi |
| `Ins` | Panelaren hautapena ilarara gehitu |
| `Del` | Kurtsorearen azpiko pista ilaratik kendu |

Tekla berberak daude leihoaren *Erreproduzigailua* menuan, eta beste tekla batzuei esleitu dakizkieke
`Aukerak > Konfigurazioa > Laster-teklak` atalean.

## Navigator ixten denean

Musika gelditu egiten da. `stop_on_exit` desaktibatuta badago, jotzen jarraitzen du, eta hurrengo Navigator-ek ilara
bera hartzen du.

## Ezarpenak

`navigator.ini` fitxategian, `[plugin_player]` atalean:

| Ezarpena | Zer egiten du |
|---|---|
| `enter_plays` | `Enter` teklak soinu-fitxategi batean jo egiten du, `extensions.ini` fitxategiak dioenaren ordez (hasieran desaktibatuta) |
| `stop_on_exit` | Musika gelditu egiten da Navigator ixten denean (hasieran aktibatuta) |
| `mpv_options` | mpv zerekin abiarazten den (hasieran `--no-video`: soinua bakarrik) |
| `seek_seconds` | `Left` eta `Right` teklek zenbat egiten duten aurrera edo atzera (5) |
