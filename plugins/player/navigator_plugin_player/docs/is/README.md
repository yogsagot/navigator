# Spilari

Viðbótin player spilar tónlist í bakgrunni á meðan þú vinnur: veldu lög eða heilar möppur á spjaldi og spilaðu þau,
og lítill gluggi sýnir röðina. Hún notar [mpv](https://mpv.io), sem þarf að vera uppsett (pakkinn `mpv`); án þess eru
skipanirnar gráar og segja frá því.

## Spilun

`Tól > Viðbætur > Spilunarröð`, eða hægrismellivalmynd (undir *Viðbætur*) hljóðskráar eða möppu:

| Skipun | Hvað hún gerir |
|---|---|
| *Spila valið* | Spilar völdu skrárnar (eða þá undir bendlinum) strax, í stað þess sem var í röðinni |
| *Bæta í röðina* | Bætir þeim aftan við það sem er í röðinni; spilar þær ef ekkert er í spilun |
| *Sýna spilara* | Opnar glugga raðarinnar |
| *Stöðva* | Hættir spilun og tæmir röðina |

Mappa er spiluð í heild, með öllu sem í henni er. Spilunarlistar (`.m3u`, `.pls`, `.cue`) eru spilaðir eins og
listinn sem þeir eru.

## Spilarinn

Glugginn sýnir hvað er í spilun, hversu langt það er komið, hljóðstyrkinn og röðina (`▶` merkir lagið sem er í
spilun). Þótt honum sé lokað heldur tónlistin áfram; *Sýna spilara* opnar hann aftur. Lyklar hans:

| Lykill | Hvað hann gerir |
|---|---|
| `Space` | Gera hlé, eða spila aftur |
| `Enter` | Spila lagið undir bendlinum |
| `Ctrl+Right` / `Ctrl+Left` | Næsta / fyrra lag |
| `Right` / `Left` | Spóla áfram / til baka (5 sekúndur) |
| `Gray +` / `Gray -` | Hækka / lækka hljóðstyrk |
| `Ins` | Bæta vali spjaldsins í röðina |
| `Del` | Fjarlægja lagið undir bendlinum úr röðinni |

Sömu skipanir eru í valmyndinni *Spilari* í glugganum, og hægt er að tengja þær öðrum lyklum í
`Valkostir > Uppsetning > Flýtilyklar`.

## Þegar Navigator hættir

Tónlistin stöðvast. Sé `stop_on_exit` af heldur hún áfram, og næsti Navigator tekur við sömu röð.

## Stillingar

Í `navigator.ini`, undir `[plugin_player]`:

| Stilling | Hvað hún gerir |
|---|---|
| `enter_plays` | `Enter` á hljóðskrá spilar hana, í stað þess sem `extensions.ini` segir (af í byrjun) |
| `stop_on_exit` | Tónlistin stöðvast þegar Navigator hættir (á í byrjun) |
| `mpv_options` | Það sem mpv er ræst með (`--no-video` í byrjun: aðeins hljóð) |
| `seek_seconds` | Hversu langt `Left` og `Right` spóla (5) |
