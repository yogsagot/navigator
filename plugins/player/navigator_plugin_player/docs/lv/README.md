# Atskaņotājs

Atskaņotāja spraudnis atskaņo mūziku fonā, kamēr jūs strādājat: atlasiet panelī dziesmas vai veselas direktorijas un
atskaņojiet tās, un neliels logs rāda rindu. Tas izmanto [mpv](https://mpv.io), kam jābūt instalētam (pakotne `mpv`);
bez tā komandas ir pelēkas un pasaka, kāpēc.

## Atskaņošana

`Rīki > Spraudņi > Atskaņošanas rinda` vai skaņas faila vai direktorijas konteksta izvēlne (zem *Spraudņi*):

| Komanda | Ko tā dara |
|---|---|
| *Atskaņot atlasītos* | Atskaņo atlasītos failus (vai to, uz kura ir kursors) tūlīt, rindā esošā vietā |
| *Pievienot rindai* | Pievieno tos aiz tā, kas jau ir rindā; atskaņo tos, ja nekas netiek atskaņots |
| *Rādīt atskaņotāju* | Atver rindas logu |
| *Apturēt* | Aptur atskaņošanu un iztukšo rindu |

Direktorija tiek atskaņota visa, ar visu, kas tajā ir. Atskaņošanas saraksti (`.m3u`, `.pls`, `.cue`) tiek atskaņoti
tā, kā tie ir sastādīti.

## Atskaņotāja logs

Logs rāda, kas skan, cik tālu tas ir pavirzījies, skaļumu un rindu (`▶` iezīmē celiņu, kas skan). Aizverot logu,
mūzika turpina skanēt; *Rādīt atskaņotāju* to atver atkal. Tā taustiņi:

| Taustiņš | Ko tas dara |
|---|---|
| `Space` | Pauze vai atskaņot atkal |
| `Enter` | Atskaņot celiņu, uz kura ir kursors |
| `Ctrl+Right` / `Ctrl+Left` | Nākamais / iepriekšējais celiņš |
| `Right` / `Left` | Pārtīt uz priekšu / atpakaļ (5 sekundes) |
| `Gray +` / `Gray -` | Skaļāk / klusāk |
| `Ins` | Pievienot rindai paneļa atlasi |
| `Del` | Izņemt no rindas celiņu, uz kura ir kursors |

Tās pašas komandas ir loga izvēlnē *Atskaņotājs*, un tās var piesaistīt citiem taustiņiem
`Iestatījumi > Konfigurācija > Taustiņu piesaiste`.

## Kad Navigator beidz darbu

Mūzika apstājas. Ja `stop_on_exit` ir izslēgts, tā skan tālāk, un nākamais Navigator turpina ar to pašu rindu.

## Uzstādījumi

Failā `navigator.ini`, sadaļā `[plugin_player]`:

| Uzstādījums | Ko tas dara |
|---|---|
| `enter_plays` | `Enter` uz skaņas faila to atskaņo, nevis dara to, ko saka `extensions.ini` (sākumā izslēgts) |
| `stop_on_exit` | Mūzika apstājas, kad Navigator beidz darbu (sākumā ieslēgts) |
| `mpv_options` | Ar ko mpv tiek palaists (sākumā `--no-video`: tikai skaņa) |
| `seek_seconds` | Cik tālu pārtin `Left` un `Right` (5) |
