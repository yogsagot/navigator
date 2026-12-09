# Tól

## Ferlalisti

*Tól > Ferlalisti* sýnir ferlin sem eru í gangi.

![Glugginn Ferlalisti: átta ferli með notanda, stöðu, CPU-hlut, minni og skipun](shots/process-list.svg)

| Lykill | Hvað hann gerir |
|---|---|
| Innsláttur, `F4` | Sía listann í ferlin þar sem skipun, nafn, notandi eða númer inniheldur textann; `Esc` hreinsar hann |
| `Ctrl+T` | Sýna ferlin sem tré af foreldrum og börnum |
| `Ctrl+H` | Sýna aðeins þín eigin ferli |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | Raða eftir númeri, notanda, stöðu, CPU-álagi, minni, skipun |
| `Left`, `Right` | Fletta löngum skipunum |
| `F3` | Sýna upplýsingar um ferli |
| `F7` | Senda merki sem þú velur |
| `F8`, `Del` | Enda ferlið, eftir að hafa spurt |
| `Ctrl+R` | Lesa listann aftur |

Smellur á titil dálks raðar eftir honum. Þegar merki er hafnað vegna skorts á heimild býðst þér að senda
það sem root.

## Þjónustur

*Tól > Þjónustur* birtir þjónustur kerfisins og stjórnar þeim, í gegnum systemd, OpenRC, runit eða SysVinit.

![Glugginn Þjónustur: sjö einingar með stöðu sinni og hvort þær ræsast við ræsingu](shots/services.svg)

| Lykill | Hvað hann gerir |
|---|---|
| `Enter` | Sýna upplýsingar um þjónustu |
| `F3` | Sýna annál hennar og fylgja honum |
| `F4` | Breyta stillingum hennar |
| `F5`, `F6`, `F7` | Ræsa, endurræsa, endurhlaða |
| `F8`, `Del` | Stöðva, eftir að hafa spurt |
| `Ctrl+E`, `Ctrl+D` | Virkja og afvirkja ræsingu við ræsingu kerfis |
| `Ctrl+U` | Sýna þínar eigin þjónustur |
| `Ctrl+A` | Sýna einingar af öllum gerðum |
| `Ctrl+S` | Sía listann |
| `Ctrl+R` | Lesa listann aftur |

Að breyta kerfisþjónustu krefst yfirleitt root, sem þér býðst.

## Kerfisvaki

*Tól > Kerfisvaki* sýnir álagið á hvern örgjörva, minnið og skiptiminnið í notkun, og hitastigið og
viftuhraðann sem vélin tilkynnir.

![Glugginn Kerfisvaki: stika fyrir hvern örgjörva, minni og skiptiminni, og tvö hitastig](shots/system-monitor.svg)

## Umhverfi breytt

*Tól > Breyta umhverfi* sýnir umhverfisbreyturnar sem forrit ræst úr Navigator fá og leyfir þér að
breyta þeim.

![Ritill umhverfisbreyta: breyturnar í lista og gildi þeirrar sem er undir bendlinum](shots/environment.svg)

- *Breytur* birtir nöfnin. Gildi þeirrar sem er undir bendlinum er á línunni *Gildi*, þar sem þú getur breytt
  því.
- *Endurnefna* gefur breytunni annað nafn.
- *Bæta við* bætir við nýrri breytu.
- *Eyða* fjarlægir breytuna undir bendlinum.
- *Í lagi* heldur breytingunum; *Hætta við* fleygir þeim öllum.

Breytingarnar ná til forritanna sem Navigator ræsir upp frá því: ytri skoðarans og ritilsins, skipana
notandavalmyndarinnar og skeljarinnar í stjórnborðinu. Þær gilda þar til þú yfirgefur Navigator.

## Kerfisupplýsingar

*Tól > Kerfisupplýsingar* sýnir hvað vélin er: *Móðurborð* og örgjörva, *Diskar*, *Minni*, og undir
*Annað* kerfið, kjarna þess, nafn vélarinnar og hversu lengi hún hefur verið í gangi.

![Glugginn Kerfisupplýsingar: móðurborðið, diskarnir, minnið og kerfið](shots/system-information.svg)

## Dagatal

*Tól > Dagatal* sýnir mánuð, með deginum í dag merktum. Undir vikunum er dagurinn undir bendlinum skrifaður út
á dagsetningarsniði stillinganna [Land](settings.md#land).

![Glugginn Dagatal sem sýnir janúar 2026](shots/calendar.svg)

| Lykill | Hvað hann gerir |
|---|---|
| Örvar | Færa sig frá degi til dags |
| `PgUp`, `PgDn` | Fyrri og næsti mánuður |
| `Ctrl+PgUp`, `Ctrl+PgDn` | Fyrra og næsta ár |
| `M`, `Y` | Velja mánuð, eða ár, af lista |
| `T` | Fara á daginn í dag; einnig hnappurinn *Fara á daginn í dag* |
| `C` | Skipta á milli hins dagatalsins og þess gregoríska |
| `Esc` | Loka dagatalinu |

Valmyndin *Dagatal* hefur sömu skipanir og tvær til viðbótar. *Dagatalskerfi* sýnir mánuðinn í öðru dagatali,
til dæmis því hebreska, íslamska eða persneska. *Dagatalssýn* segir hvað af því er sýnt við hlið gregoríska
mánaðarins: mánuður þess einn, dagurinn skrifaður út í því undir gregoríska mánuðinum, mánuður þess með
gregoríska deginum skrifuðum út undir, eða mánuðirnir tveir hlið við hlið.

## Stafatafla

`Ctrl+B`, eða *Tól > Stafatafla*, finnur staf og slær hann inn þar sem bendillinn er.

![Glugginn Stafatafla: blokkirnar til vinstri, stafir Basic Latin, og nafn og kóðar þess sem er valinn](shots/character-table.svg)

- *Leita* finnur stafi eftir nafni, til dæmis `arrow` eða `euro`.
- Listinn til vinstri velur hóp stafa og línan undir honum þrengir hópana eftir nafni.
- Netið til hægri sýnir hópinn. Stafnum undir bendlinum er lýst neðst.
- *Setja inn* slær stafinn inn og *Afrita* setur hann á klippiborðið.

Á útstöð sem er stillt á hreina ASCII-stafi er taflan *ASCII-tafla* DOS Navigator: 256 stafir,
með kóða þess sem er undir bendlinum í tugakerfi og hex.

## SmartPad

`Alt+Q`, eða *SmartPad* í valmyndinni `≡`, opnar minnisblað sem er geymt frá einni lotu til annarrar. Í hvert
sinn sem það opnast bætir það línu með dagsetningu og tíma aftan við og setur bendilinn undir hana, svo blaðið
les sem annáll. Það er [ritils](editor.md)gluggi og það vistar sig sjálft þegar þú lokar því.

## Kerfisvalmyndin

Valmyndin `≡`, við vinstri enda valmyndastikunnar, hefur það sem tilheyrir Navigator í heild.

| Atriði | Hvað það gerir |
|---|---|
| *Um* | Sýnir útgáfuna, leyfið og höfundinn |
| *Skipanaspjald* | Finnur hvaða [skipun](windows.md#skipanaspjald) sem er eftir nokkrum stöfum hennar |
| *Endurteikna skjá* | Málar allan skjáinn aftur, yfir það sem annað forrit skildi eftir á honum |
| *Skjáhvíld* | Ræsir skjáhvíluna núna |
| *Skjámynd*, `Shift+Alt+Ins` | Afritar ferhyrning af skjánum á klippiborðið |
| *Notandaskjár*, `Alt+F5` | Sýnir [stjórnborðið](console.md#stjórnborðið) þar til ýtt er á lykil |
| *Úttaksgluggi*, `Ctrl+O` | Leggur gluggana til hliðar til að slá inn í stjórnborðið og kemur þeim til baka |
| *SmartPad*, `Alt+Q` | Opnar [minnisblaðið](#smartpad) |
| *Ruslafata af/á* | Sýnir eða felur ruslafötuna sem skrám er sleppt á til að eyða þeim |
| *Leikir > Tetris og Pentix*, `Alt+F9` | Opnar [leikinn](game.md) |

`Alt+X` yfirgefur Navigator. Hann spyr fyrst; *Ekki spyrja aftur* í spurningunni, eða *Staðfesta hætta* á síðunni
[Staðfestingar](settings.md#staðfestingar), slekkur á spurningunni.
