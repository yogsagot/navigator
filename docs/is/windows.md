# Gluggar

Skráastjórar, skoðarar, ritlar og tól opnast hvert í sínum glugga á skjáborðinu. Valmyndin *Gluggi* raðar þeim.

## Að vinna með glugga

| Lykill | Hvað hann gerir |
|---|---|
| `F9` | Fara í næsta glugga |
| `Shift+F9` | Fara í fyrri glugga |
| `Alt+0` | Birta gluggana |
| `Alt+Z` | Stækka gluggann yfir allt skjáborðið, og til baka |
| `Ctrl+F5` | Færa gluggann með örvunum, eða breyta stærð hans með `Shift` og örvunum; `Enter` heldur honum, `Esc` setur hann til baka |
| `Ctrl+F4` | Loka glugganum |

*Gluggi > Flísa* og *Stalla* raða öllum gluggum í einu og *Loka öllum* lokar þeim öllum. Með músinni dregurðu
glugga á efri brún hans, breytir stærð hans á neðra hægra horninu og smellir á glugga til að fá hann fram.

Hver gluggi hefur númer, sem er sýnt í gluggalistanum.

## Tvær sýnir á einn texta

*Gluggi > Ný sýn*, eða *Ritill > Skrá > Ný sýn*, opnar annan glugga á texta ritilsins sem er fremst. Báðir sýna
sama textann: það sem þú skrifar í öðrum birtist í hinum, og þeir deila einni afturköllunarsögu og einni vistun.
Hvor hefur sinn bendil, flettingu og blokk, svo þú getur unnið á tveimur stöðum langrar skrár í einu.

## Aðgerðir í bakgrunni

Afritun, færslu eða eyðingu er hægt að senda í bakgrunninn með *Bakgrunnur* í framvinduglugga hennar. Prósenta á
valmyndastikunni sýnir þá hversu langt hún er komin, og `?` að hún bíður eftir svari. *Gluggi > Bakgrunnsaðgerð*,
eða smellur á prósentuna, kallar framvinduglugganum fram aftur; ef fleiri en ein aðgerð er í gangi telur hann þær
fyrst upp, elstu fyrst, með bendilinn á einni sem bíður eftir svari.

## Að vista skjáborðið

*Valkostir > Vista skjáborð* geymir gluggana sem eru opnir: hvern skráastjóra með möppum, sýnum og röðun spjalda
hans, hvern ritil á skrá hans og stað, hvern skoðara á skrá hans og stað, hverja töflu á færslu hennar, trégluggann,
gluggann Drif, reiknivélina, dagatalið og hvar hver gluggi stendur. *Valkostir > Hlaða skjáborði* lokar gluggunum
sem eru opnir núna og setur þá geymdu aftur á sinn stað; virka spjaldið helst í möppunni sem það er í núna, nema
*Halda möppu* sé hakað á síðunni [Ræsing](settings.md#ræsing) í stillingunum. Með *Vista skjáborð sjálfkrafa* hakað
þar er skjáborðið vistað þegar þú hættir og sett aftur við næstu ræsingu; möppur sem gefnar eru upp á
[skipanalínunni](command-line.md) ganga fyrir þeim vistuðu.

## Gluggalisti

`Alt+0`, eða *Gluggi > Listi*, telur upp opnu gluggana, þann fremsta fyrst.

![Glugginn Gluggastjóri með fjórum gluggum: ritli, skoðara, reiknivél og skráastjóra](shots/window-list.svg)

- *Í lagi*, eða `Enter`, fer í gluggann undir bendlinum.
- Tölustafur fer beint í gluggann með því númeri.
- *Loka* lokar glugganum undir bendlinum. Listinn helst opinn, svo þú getir lokað fleiri en einum.
- *Hætta við* skilur allt eftir eins og það er.

## Skipanaspjald

`Alt+Shift+P`, eða *Skipanaspjald* í valmyndinni `≡`, telur upp hverja skipun sem á við þar sem þú ert: atriði
valmyndanna, þar á meðal þau sem tilheyra virka glugganum, og skipanirnar sem aðeins lykill keyrir. Hver er sýnd með
lykli sínum og sú sem getur ekki keyrt núna er grá.

![Skipanaspjaldið með 'copy' skrifað og skipanirnar þrjár sem passa](shots/command-palette.svg)

Skrifaðu nokkra stafi skipunar, í réttri röð, til að þrengja listann. `Enter` keyrir skipunina undir bendlinum og
`Esc` lokar listanum.
