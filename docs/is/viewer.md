# Skoðarinn

`F3` sýnir skrána undir bendlinum án þess að breyta henni. Skoðarinn opnast strax, sama hversu stór skráin er.

![Skoðarinn á Python-skrá, textinn litaður og staðan í skránni á neðri rammanum](shots/viewer.svg)

## Lyklar

| Lykill | Hvað hann gerir |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Fletta |
| `F2` | Brjóta langar línur eða hætta að brjóta þær |
| `F4` | Skipta á milli texta, hex og dump |
| `F5` | Fara á vistfang |
| `F6` | Breyta stafasíunni |
| `F7` | Leita; `Shift+F7` leitar aftur, `Ctrl+F7` aftur á bak |
| `Shift+F3` | Sýna Markdown-, HTML- eða álíka skrá sem útlit eða sem frumtexta |
| `Shift+F4` | Breyta skránni |
| `Shift+F5` | Vista skrána undir öðru nafni |
| `Shift+F6` | Velja kóðunina sem textinn er lesinn í |
| `Ctrl+T` | Fylgja enda skráar sem er að stækka |
| `Ctrl+G` | Sýna aðeins línurnar sem passa við texta |
| `Alt+PgDn` | Birta skrárnar sem voru skoðaðar áður |
| `Esc`, `F3` | Loka skoðaranum |

![Sama skráin í hex-ham: færslan, bætin og stafirnir sem þau eru](shots/viewer-hex.svg)

Sömu skipanir eru í valmyndinni *Skoða*, sem er á valmyndastikunni á meðan skoðari er opinn.

Í hex-ham má breyta bætum: sláðu hex-tölustafi yfir þau eða ýttu á `Tab` og sláðu inn stafi. `Shift+F2` skrifar
breytingarnar í skrána.

## Skrá opnuð

| Lykill eða atriði | Hvað það gerir |
|---|---|
| `F3`, *Skrá > Skoða > Eins og er* | Skoðar skrána undir bendlinum á þann hátt sem hentar gerð hennar best, sjá hér að neðan |
| `Alt+F3`, *Skrá > Skoða > Önnur sýn* | Skoðar hana í skoðara Navigator, aldrei sem töflu, safnskrá eða með forriti úr `viewers.ini` |
| *Skrá > Skoða > Sem texta*, *Sem hex* | Opnar skoðarann í textaham eða hex-ham |
| *Skrá > Skoða > Sem gagnagrunn* | Opnar dBase- eða SQLite-skrá sem [töflu](#töflur), hvað sem hún heitir |
| *Skrá > Skoða > Sem reiknivang* | Opnar CSV- eða TSV-skrá sem töflu |
| *Skrá > Skoða > Opna...* | Skoðar skrá sem þú velur í [skráarglugga](dialogs.md#að-velja-skrá), án þess að skráastjóri þurfi að vera opinn |
| `Alt+PgDn` | Skoðar skrá af listanum yfir skrár sem voru skoðaðar áður |

`F3` opnar dBase-, SQLite- eða CSV-skrá sem töflu og fer inn í safnskrá, eins og `Enter` gerir. Annars sýnir
forritið, sem `viewers.ini` nefnir fyrir skrána, hana ([skráartengingar](user-menu.md#skráartengingar)), ef það er
til; ella gerir skoðari Navigator það. Þegar slökkt er á *Innbyggður skoðari* á síðunni [Kerfi](settings.md#kerfi) í
stillingunum keyrir `F3` forritið úr `viewers.ini`, annars `$PAGER`.

`F3` á möppu telur stærð alls sem í henni er.

## Hvað er sýnt sérstaklega

Sumar skrár eru sýndar sem eitthvað annað en textinn þeirra. `Shift+F3`, eða *Skoða > Álagningarsýn*, skiptir
á milli þess og texta skrárinnar sjálfrar; merki á neðri rammanum, til dæmis `{Markdown}`, er yfirstrikað á
meðan textinn er sýndur, og smellur á það skiptir líka.

![Markdown-skrá sýnd sem síða: fyrirsögn undirstrikuð, málsgrein, listi með punktum og tafla, og {Markdown} á neðri rammanum](shots/markup-view.svg)

- **Markdown og HTML** eru sýnd sem síða: fyrirsagnir, listar, töflur, tilvitnanir og
  kóðablokkir settar upp og málsgreinar látnar flæða eftir breidd gluggans. Útstöðin þín getur opnað tengil á
  síðunni. Leit með `F7` leitar í texta skrárinnar sjálfrar og sýnir staðinn á síðunni.
- Með [viðbótinni](plugins.md) *documents* eru **reStructuredText-, EPUB-, Word- og OpenDocument-skrár** líka sýndar sem síða,
  og **PDF** sem texti, síða fyrir síðu: myndir í því eru slepptar og `F7` finnur ekki textann í PDF-skrá, því
  hann er pakkaður inni í skránni.
- **ANSI-list** (`.ans`) er teiknað í eigin litum, eins og DOS-skjár eða BBS teiknaði það: kubbar og línur kóðasíðu
  437, sextán VGA-litir og hreyfingar bendilsins. `Shift+F3` sýnir stýrikóðana í staðinn.
- **Mynd** er teiknuð sem mynd á útstöð sem getur það, með myndsamskiptareglum kitty eða sixel. Flestar
  gerðir mynda þurfa Python-pakkann Pillow (`pip install navigator-fm[images]`); án hans er aðeins PNG teiknað á
  kitty. Annars staðar eru bæti myndarinnar sýnd. `--graphics` á
  [skipanalínunni](command-line.md#litir-og-stafir) segir hvað útstöðin getur þegar það mistekst að spyrja hana.
- **JSON, YAML, TOML, XML og property list** opnast sem texti og `Shift+F3` sýnir þau sem [gagnatré](#gagnatréð).
- **dBase-, SQLite- og CSV-skrár** opnast sem [tafla](#töflur) af færslum í sérstökum glugga.

Skrá sem er stærri en 4 MB, eða mynd sem er stærri en 64 MB, er sýnd sem texti. Stillingarnar
[Gerðir skoðara](settings.md#gerðir-skoðara) segja hvaða gerðir eru sýndar sérstaklega og eftir hvaða skráargrímum.

## Flýtiskoðun

`Ctrl+Q` sýnir skrána undir bendlinum þar sem hitt spjaldið er og fylgir bendlinum þegar hann hreyfist. `Tab`
færir lyklaborðið inn í sýnina, þar sem lyklar skoðarans virka.

![Flýtiskoðun á stað hægra spjaldsins: texti LICENSE-skrárinnar undir bendli vinstra spjaldsins](shots/quick-view.svg)

## Leit

`F7` leitar í skránni. `Shift+F7` leitar aftur og `Ctrl+F7` leitar aftur á bak.

![Leitargluggi skoðarans: textinn, sami textinn sem hex-bæti, valkostir og stefnan](shots/viewer-find.svg)

- *Leita að* er textinn sem leitað er að. *Hex* er sama leit skrifuð sem bæti í hex-tölustöfum; sláðu inn í
  þá línu sem hentar því sem þú leitar að.
- *Hástafanæmt* greinir stóra stafi frá litlum.
- *Heil orð* sleppir texta þar sem hann er hluti af lengra orði.
- *Stefna*: *Fram* í átt að enda skrárinnar eða *Aftur* í átt að upphafi hennar.

Leit í stórri skrá sýnir framvindu sína og *Stöðva*, `Esc` eða `Enter` endar hana.

## Farið á vistfang

`F5` í hex-ham biður um *Vistfang*, stað í skránni skrifaðan í hex, og sýnir skrána þaðan.

## Línur síaðar

`Ctrl+G`, eða *Skoða > Sía línur*, sýnir aðeins línurnar sem innihalda texta.

![Glugginn Sía línur: textinn error og valkostirnir Regluleg segð, Hástafanæmt og Snúa við](shots/filter-lines.svg)

- *Regluleg segð* tekur textann sem reglulega segð.
- *Hástafanæmt* greinir stóra stafi frá litlum.
- *Snúa við (línur sem passa ekki)* sýnir línurnar sem innihalda hann ekki.

## Gagnatréð

`Shift+F3` á JSON-, YAML-, TOML-, XML- eða property-list-skrá sýnir gögn hennar sem tré og `Shift+F3` aftur fer
til baka í textann. Neðsta línan er slóð hnútsins undir bendlinum.

![Gagnatré JSON-skrár: lyklar hennar og gildi, greinarnar panels og servers opnar, og .panels, slóð hnútsins undir bendlinum, neðst](shots/data-tree.svg)

| Lykill | Hvað hann gerir |
|---|---|
| `F7` | Leita í lyklum og gildum; `Shift+F7` leitar aftur |
| `Ctrl+S` | Finna lykil um leið og þú slærð hann inn |
| `Ctrl+Ins` | Afrita slóð hnútsins á klippiborðið |
| `Ctrl+Shift+C` | Afrita gildi hnútsins á klippiborðið |
| `Shift+F4` | Breyta skránni |
| `Esc` | Loka glugganum |

Valmyndin *Gögn* hefur sömu skipanir, og *Opna allt*.

## Leit í töflu

`F7` í töflunni leitar í færslunum að texta. `Shift+F7` endurtekur leitina.

- *Leitartexti* er textinn sem leitað er að.
- *Hástafanæmt* greinir stóra stafi frá litlum.
- *Umfang*: *Í reit bendils* leitar aðeins í dálkinum sem bendillinn er í, *Allir reitir* í öllum dálkum.
- *Stefna*: *Fram* frá bendlinum í átt að síðustu færslu, *Aftur* í átt að þeirri fyrstu, eða *Allt umfang*
  frá fyrstu færslu.

## Töflur

dBase-, SQLite- eða CSV-skrá opnast sem tafla af færslum.

![CSV-skrá sem tafla: hausalína með fimm dálkum og átta færslur, og 1/8 á neðri rammanum](shots/table-view.svg)

- `F2` sýnir gerð töflunnar: reiti hennar og gerðir þeirra.
- `F3` á minnisreit sýnir texta minnisins í glugga, þar sem lyklar skoðarans virka.
- `F6` á SQLite-skrá biður um fyrirspurn. Aðeins fyrirspurn sem les er keyrð; skránni er aldrei breytt.
- `Shift+F6` á CSV- eða TSV-skrá stillir hvernig hún er skorin í reiti: *Skiltákn* (*Komma*, *Semíkomma*,
  *Dálkstafur*, *Pipe*, eða *Annað* með stafnum slegnum við hliðina), hvort *Fyrsta lína er haus* og
  *Kóðun*.
