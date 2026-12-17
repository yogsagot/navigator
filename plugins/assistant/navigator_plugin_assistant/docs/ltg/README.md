# Asistents

Asistenta spraudnis lyudz Claude, Anthropic māksleiguo intelekta modeli, izskaidruot failus, uzrakstit čaulys komandu
tam, kū jius aprakstit, i rakstit īsyuteijumu ziņuojumus. Tys kaut kū syuta tik tod, kod jius izvielejat vīnu nu juo
komandu, i pyrma sesejis pyrmuo pīprasejuma pasoka, kū tys syuta.

Vajag Anthropic API atslāgu nu Claude Console (`console.anthropic.com`). Īstatit jū
`Īstatejumi > Parametri > Asistents` ar *API atslāga...* voi vidis mainīgajā `ANTHROPIC_API_KEY`. Jo Anthropic
komandrindys reikā ir pīsasaceits (`ant auth login`), tys tik izmontuots, kod atslāga nav īstateita. Par
pīprasejumim moksoj atslāgys konts.

## Komandys

| Komanda | Kur | Kū tei dora |
|---|---|---|
| *Izskaidruot itū failu* | `Reiki > Spraudni > Asistents`, faila lobuo klikšķa izvieļne (zam *Spraudni*) | Syuta failu zam kursora i attaisa Claude izskaidrojumu skotuojā: kas tys ir par failu, kai tys sataiseits, kas jamā izaceļ |
| *Kūpsavylkt itū failu* | Tys pats | Faila byuteiba dažūs teikumūs i juo golvonī punkti |
| *Komanda piec apraksta...* | `Reiki > Spraudni > Asistents` | Vaicoj, kū komandai juodora, i līk Claude uzrakstītū komandu komandrindā ar pīzeimi, kū tei dora. **Tei natik palaista**: izlasit jū, jo vajag, mainit i nūspīdit `Enter` poši |
| *Īteikt ziņuojumu (Asistents)...* | Git spraudņa īsyuteišonys lūga izvieļne `Git dorbeibys` | Syuta tū, kas pīvīnuots (`git diff --cached`), i līk Claude uzrakstītū ziņuojumu ziņuojuma rindā. Pyrma īsyuteišonys jū lobojit |

Atbiļdis iz *Izskaidruot* i *Kūpsavylkt* ir Markdown lopys, kas glabojās Navigator kešatmiņys direktorejā, tod juos
var attaiseit vēļreiz nu `Skateišonys viesture`.

## Kas tik syuteits

- *Izskaidruot* i *Kūpsavylkt*: faila nūsaukums i juo teksts. Par failu, kas leluoks par īstatejumūs nūteiktū rūbežu
  (suokumā 256 KiB), tik vaicuots: var syuteit juo pyrmū daļu voi nikuo. Binarī faili natik syuteiti.
- *Komanda piec apraksta*: tys, kū īrakstejat, aktivuo paneļa direktorejis ceļš, jiusu čaulys i operetājsistemys
  nūsaukums. Nikaidu failu nūsaukumu i nikaida failu satura.
- *Īteikt ziņuojumu*: pīvīnuotuos izmainis, leidz tai pošai rūbežai.

Kotrys Navigator sesejis pyrmais pīprasejums pyrma syuteišonys vaicoj, nūsaucūt, kas tiks syuteits i kurs modelis.
Nikas natik syuteits, kod Navigator suoc, kod tik nūlaseits direktorejis saroksts voi kod jius skotuotēs failu.

Kod modelis atsasoka atbiļdēt, jums tū pasoka. Ar Opus i Sonnet pīprasejumā ir Anthropic servera pusis rezervis
variants: jo vīns modelis atsasoka drūšeibys dēļ, juo vītā tymā pošā pīprasejumā atbiļd cyts, Anthropic izvēlēts
modelis.

## Īstatejumi

`Īstatejumi > Parametri > Asistents`:

| Īstatejums | Kū tys dora |
|---|---|
| *Modelis* | Claude Opus 5.5 (spiejeiguokais, suokumā), Sonnet 5.5 (uotruoks, par pusi lātuoks) voi Haiku 5.5 (uotruokais i lātuokais) |
| *Pyuleņs* | Cik daudz modelis dūmoj, pyrma atbiļd. Suokumā *Vydejs*; *Augsts* ir lānuoks i moksoj vairuok, *Zams* ir uotruoks |
| *Leluokuo syutamuo faila daļa* | Rūbeža KiB, viers kuruos par failu tik vaicuots |
| *Jautuot pyrma sesejis pyrmuo pīprasejuma* | Izslāgts: nikas natik vaicuots, jo vīn fails nav par lelu |
| *API atslāga...* | Īstota atslāgu, kas glabojās dorbvirsmys atslāgu saiškī, kod atzeimāts *Saglobuot atslāgu saiškī*, cytaiž `navigator.ini` kai vīnkuoršs teksts. Tukša atslāga jū nūjem. Rinda blokus pasoka, nu kurīnes nuok izmontuotuo atslāga |
