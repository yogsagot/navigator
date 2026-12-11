# Ritillinn

`F4` opnar skrána undir bendlinum í ritlinum. Hver skipun er einnig í valmyndinni *Ritill*, sem er á valmyndastikunni
meðan ritill er opinn.

![Ritillinn á Python-skrá: textinn litaður, og línan, dálkurinn, línulokin og kóðunin á neðri rammanum](shots/editor.svg)

## Lyklar

| Lykill | Hvað hann gerir |
|---|---|
| `F2` | Vista |
| `Shift+F2` | Vista undir öðru nafni |
| `Ctrl+F4` | Loka ritlinum; hann spyr fyrst ef textanum var breytt |
| `Alt+Backspace` | Afturkalla |
| `Alt+Shift+Backspace` | Endurgera |
| `Ctrl+Y` | Eyða línunni |
| `Ctrl+Backspace` | Eyða orðinu til vinstri |
| `Ctrl+N` | Setja inn línu |
| `F7`, `Ctrl+F7` | [Leita og skipta út](#leita-og-skipta-út) |
| `Alt+G` | [Fara í línu](#fara-í-línu) |
| `Alt+PgUp` | Sýna lista yfir skrár sem hefur verið breytt áður |

## Að opna skrá

| Lykill eða valmyndaratriði | Hvað það opnar |
|---|---|
| `F4` | Skrána undir bendlinum |
| `Alt+F4`, `Ctrl+K`, *Skrá > Breyta > Önnur breyting* | Skrána undir bendlinum í hinum ritlinum: sjá hér á eftir |
| `Shift+F4`, *Skrá > Breyta > Breyta nýrri skrá* | Skrá sem þú nefnir í [skráarglugga](dialogs.md#að-velja-skrá). Nafn sem er ekki til enn er búið til þegar þú vistar |
| *Skrá > Breyta > Opna* | Skrá sem þú velur í skráarglugga, án þess að skráastjóri þurfi að vera með. Nafn sem er ekki til enn er búið til þegar þú vistar |
| `Alt+PgUp` | Skrá úr listanum yfir skrár sem hefur verið breytt áður |

`F4` notar ritil Navigator, og *Önnur breyting* annað forrit: það sem `editors.ini` nefnir fyrir skrána
([skráartengingar](user-menu.md#skráartengingar)), annars lista yfir ritla sem eru uppsettir í útstöðinni, svo sem
`vim` eða `nano`, og sá sem þú velur keyrir í glugga út af fyrir sig. Með *Innbyggður ritill* afhakað á síðunni
[Kerfi](settings.md#kerfi) í stillingunum skipta lyklarnir tveir um hlutverk: `F4` keyrir forritið úr `editors.ini`,
annars `$EDITOR`, og *Önnur breyting* notar ritil Navigator. `Ctrl+K` er til staðar því að margir gluggastjórar loka
útstöðinni á `Alt+F4`.

`F4` á möppu opnar [eigindi skrárinnar](file-operations.md#eigindi-skráa).

Skrá sem hefur verið breytt áður opnast þar sem þú skildir við hana.

## Blokkir og klippiborðið

Haltu inni `Shift` meðan þú færir bendilinn, eða dragðu með músinni, til að merkja blokk.

| Lykill | Hvað hann gerir |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Afrita blokkina |
| `Shift+Del`, `Ctrl+X` | Klippa blokkina |
| `Shift+Ins`, `Ctrl+V` | Líma |
| `Ctrl+Del` | Eyða blokkinni |
| `Alt+Shift+I`, `Alt+Shift+O` | Draga blokkina inn og út |
| `Alt+Shift+U`, `Alt+Shift+L` | Gera blokkina að hástöfum, lágstöfum |
| `Alt+T` | Raða línum blokkarinnar |
| `Alt+H` | Fela eða sýna blokkina |

[Afrita og líma](clipboard.md) útskýrir hvaða afritunar- og límlyklar virka í hvaða útstöð.

Undirvalmyndin *Valkostir* breytir hegðun þessa glugga, svo sem sjálfvirkri inndrætti, línunúmerum og
setningarlitun. Hvað nýr ritill byrjar með er stillt á síðunni [Ritill/Skoðari](settings.md#ritillskoðari) í
stillingunum.

## Leita og skipta út

`F7` finnur texta og `Ctrl+F7` skiptir honum út. `Shift+F7` endurtekur síðustu leit, þar með talda útskiptingu.

Glugginn opnast með ágiskun á því sem þú leitar að: merkti textinn ef hann er á einni línu, annars orðið undir
bendlinum.

![Gluggi ritilsins Skipta út: textinn sem á að finna, nýi textinn, valkostir, stefna, umfang og upphaf](shots/editor-replace.svg)

- *Leitartexti* er textinn sem á að leita að. `Down` á línunni opnar feril fyrri leita.
- *Nýr texti*, við útskiptingu, er það sem sett er í staðinn.

### Valkostir

- *Hástafanæmt* greinir stóra stafi frá litlum.
- *Aðeins heil orð* sleppir samsvörun sem er hluti af lengra orði.
- *Spurja við skipti* spyr fyrir hverja útskiptingu: *Já*, *Nei*, *Öllum* fyrir þessa og allar síðari, eða *Hætta
  við*.

### Hvar á að leita

- *Stefna*: *Fram* í átt að enda textans, eða *Aftur* í átt að upphafi hans.
- *Umfang*: *Allt* leitar í öllum textanum, *Valinn texti* aðeins í merktu blokkinni.
- *Upphaf*: *Allt umfang* byrjar í upphafi umfangsins, *Frá bendli* við bendilinn.

### Útskipting

*OK* skiptir út fyrstu samsvörun. *Breyta öllu* skiptir út hverri og segir hve margar voru settar í staðinn. Hægt er
að afturkalla hverja útskiptingu fyrir sig.

### Leitarstikan

`Ctrl+F` og `Ctrl+R` opna stiku inni í ritilglugganum í stað glugga. Hún finnur um leið og þú skrifar, lýsir upp
hverja samsvörun á skjánum og getur leitað með reglulegri segð.

## Fara í línu

![Glugginn Fara í línu með 120, töluna sem var slegin inn síðast, í línunni](shots/go-to-line.svg)

`Alt+G` biður um línunúmer og setur bendilinn á þá línu. Línur eru taldar frá 1. Glugginn opnast með tölunni sem þú
slóst inn síðast.

## Spássíur

![Glugginn Spássíur: vinstri spássía 0, hægri spássía 72 og inndráttur efnisgreinar 4](shots/margins.svg)

*Ritill > Efnisgrein > Spássíur* stillir þrjár tölur sem sniðun efnisgreina vinnur á milli. Þær gilda aðeins um þennan
ritilglugga; upphafsgildin koma úr uppsetningu ritilsins.

- *Vinstri spássía* er dálkurinn sem hver lína byrjar í.
- *Hægri spássía* er síðasti dálkurinn sem lína má ná í.
- *Efnisgrein* er dálkurinn sem fyrsta lína efnisgreinar byrjar í.

Til að sníða efnisgrein skaltu merkja hana sem blokk og ýta á `Alt+J` til að jafna hana beggja vegna, `Alt+L` til að
setja hana upp að vinstri spássíu, `Alt+R` upp að þeirri hægri eða `Alt+C` til að miðja hana. Öll blokkin er meðhöndluð
sem ein efnisgrein.

## Setningarlitun

Ritillinn og skoðarinn lita texta forrits, vefsíðu, stillingaskrár og margs fleira eftir því hvað hver hluti er.
Hvaða litun skrá fær ræðst af nafni hennar, í `highlight.ini`, og fyrir skriftu án þekktrar endingar af fyrstu línu
hennar, svo sem `#!/bin/sh`: *Valkostir > Breyta litamerkingarskrá* opnar þá skrá í ritlinum.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Hver kafli er [skráargríma](panels.md#skráamynstur). Fyrsti kaflinn sem passar við skrána og nefnir `lexer` velur
  málið; skrá sem enginn kafli tekur er látin Pygments eftir að giska á.
- `lexer` nefnir málið eins og Pygments nefnir það (`python3 -m pygments -L lexers` telur þau upp). `none` litar
  ekkert; `auto` lætur Pygments giska út frá nafninu og innihaldinu.
- Kafli getur einnig stillt valkosti ritilsins fyrir þær skrár, undir heitunum sem þeir hafa í `[editor]`-kafla
  `navigator.ini`: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`, `right_margin`,
  `line_ending` og fleiri. Hver kemur úr fyrsta samsvarandi kafla sem stillir hann. Athugasemdir skrárinnar sjálfrar
  telja þá alla upp. Skrá sem hefur verið breytt áður heldur þeim valkostum sem hún var skilin eftir með.

Fyrir einn glugga velur *Ritill > Skráargerð* (`Ctrl+Shift+H`) annað mál, og *Ritill > Valkostir > Setningarlitun*
kveikir og slekkur á litun. Litirnir eru þemans.
