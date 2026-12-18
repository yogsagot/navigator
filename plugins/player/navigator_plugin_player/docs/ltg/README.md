# Atskanuotuojs

Atskanuotuoja spraudnis atskanoj muziku fonā, kamer jius struodojat: atlasit paneļī dzīsmys voi veselys direktorejis i
atskanojit jūs, a nalels lūgs ruoda rindu. Tys izmontoj [mpv](https://mpv.io), kam juobyun instaleitam (pakūtne `mpv`);
bez juo komandys ir pelākys i pasoka, kuo deļ.

## Atskanuošona

`Reiki > Spraudni > Atskanuošonys rinda` voi skaņys faila voi direktorejis konteksta izvieļne (zam *Spraudni*):

| Komanda | Kū jei dora |
|---|---|
| *Atskanuot atlaseitūs* | Atskanoj atlaseitūs failus (voi tū, iz kura ir kursors) tyuleņ, rindā asūšuo vītā |
| *Pīvīnuot rindai* | Pīvīnoj jūs aiz tuo, kas jau ir rindā; atskanoj jūs, ka nikas nateik atskanuots |
| *Ruodeit atskanuotuoju* | Attaisa rindys lūgu |
| *Aptureit* | Aptur atskanuošonu i iztukšoj rindu |

Direktoreja teik atskanuota vysa, ar vysu, kas tymā ir. Atskanuošonys saroksti (`.m3u`, `.pls`, `.cue`) teik
atskanuoti taidi, kaidi jī ir sastuodeiti.

## Atskanuotuoja lūgs

Lūgs ruoda, kas skan, cik tuoli tys ir pasavērzejs, skaļumu i rindu (`▶` īzeimoj celiņu, kurs skan). Aiztaisūt lūgu,
muzika turpynoj skanēt; *Ruodeit atskanuotuoju* jū attaisa ūtreiz. Juo tausteni:

| Tausteņs | Kū tys dora |
|---|---|
| `Space` | Pauze voi atskanuot ūtreiz |
| `Enter` | Atskanuot celiņu, iz kura ir kursors |
| `Ctrl+Right` / `Ctrl+Left` | Nuokamais / īprīkšejais celiņs |
| `Right` / `Left` | Puortiņ iz prīšku / atpakaļ (5 sekundis) |
| `Gray +` / `Gray -` | Skaļuok / klusuok |
| `Ins` | Pīvīnuot rindai paneļa atlasi |
| `Del` | Izjimt nu rindys celiņu, iz kura ir kursors |

Tuos pošys komandys ir lūga izvieļnē *Atskanuotuojs*, i jūs var pīsaisteit cytim taustenim
`Īstatejumi > Konfiguraceja > Taustenu pīsaiste`.

## Kod Navigator beidz dorbu

Muzika apstuoj. Ka `stop_on_exit` ir izslāgts, jei skan tuoļuok, i nuokamais Navigator turpynoj ar tū pošu rindu.

## Īstatejumi

Failā `navigator.ini`, sadaļā `[plugin_player]`:

| Īstatejums | Kū tys dora |
|---|---|
| `enter_plays` | `Enter` iz skaņys faila jū atskanoj, nadorūt tū, kū soka `extensions.ini` (suokumā izslāgts) |
| `stop_on_exit` | Muzika apstuoj, kod Navigator beidz dorbu (suokumā īslāgts) |
| `mpv_options` | Ar kū mpv teik palaists (suokumā `--no-video`: tik skaņa) |
| `seek_seconds` | Cik tuoli puortin `Left` i `Right` (5) |
