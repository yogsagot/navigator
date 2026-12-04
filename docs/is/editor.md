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

## Skipt forskoðun

*Ritill > Valkostir > Skipt forskoðun* (`Ctrl+Shift+P`, eða `‖` á neðri rammanum) sýnir Markdown- eða HTML-skrá birta
hægra megin við textann, eins og [markup-sýn](viewer.md#hvað-er-sýnt-sérstaklega) `F3` sýnir hana, og heldur henni
í takt við það sem þú skrifar. Birta hliðin fylgir textanum: efst er sá hluti sem fyrsta lína textans á skjánum er í.
Dragðu línuna milli hliðanna til að gera hvora um sig breiðari; tvísmellur skiptir þeim aftur til helminga. Atriðið er
grátt fyrir aðrar skrár. Skrá opnast aftur með skiptingunni eins og þú skildir við hana.

![Ritillinn á Markdown-skrá: textinn til vinstri, sömu minnispunktar birtir til hægri](shots/editor-preview.svg)

## Tungumálaþjónar

Tungumálaþjónn er forrit sem skilur eitt tungumál -- Python, C, Rust, Go, TypeScript og fleiri -- og segir hvað er að
texta meðan hann er skrifaður. Með *Ritill > Valkostir > Tungumálaþjónn* kveikt opnar ritillinn textann á þjóninum
fyrir þessa skráargerð, sendir honum það sem þú skrifar og undirstrikar það sem þjónninn tilkynnir. Með *Línunúmer*
kveikt sýnir merki við hlið númersins línuna: villu, viðvörun eða athugasemd.

Þjónninn þekkir líka nöfnin í textanum: hvar hvert þeirra er skilgreint, hvar það er notað og hvað það er.

| Lykill | Hvað hann gerir |
|---|---|
| `Alt+Down` | Fara á næsta vandamál, hringinn á það fyrsta; skilaboð þess birtast í leiðinni |
| `Alt+Up` | Fara á það sem er á undan |
| `F12` | Fara þangað sem nafnið við bendilinn er skilgreint og opna skrá þess ef hún er önnur -- í verkefni, í flipa í glugga verkefnisins; nokkrir staðir eru boðnir í glugga |
| `Shift+F12` | Hver staður þar sem nafnið við bendilinn er notað, í glugga; veldu einn til að fara á hann |
| `Ctrl+Alt+Left` | Fara aftur þangað sem síðasta `F12` eða tilvísun var tekin frá; aftur til að fara á það sem er á undan |
| `Ctrl+Shift+I` | Það sem þjónninn segir um nafnið við bendilinn -- gerð þess, skjölun -- við hliðina á því, þar til næsti lykill er sleginn |
| `Ctrl+Space` | Nöfnin sem geta verið við bendilinn, í glugga undir honum; að skrifa þrengir listann, `Enter` setur það valda í stað nafnsins sem var byrjað á. Eitt eitt og sér fer strax inn |
| `Ctrl+Shift+Space` | Kallið sem bendillinn er í: færibreytur þess, sú sem verið er að skrifa auðkennd |
| `Ctrl+Alt+L` | Setja textann upp eins og þjónninn gerir: inndrætti, auð svæði, línuskil. Með blokk merkta, aðeins línur hennar, ef þjónninn getur það |
| `Shift+F6` | Endurnefna nafnið við bendilinn: spyr um nýja nafnið og breytir því síðan alls staðar þar sem það er notað |
| `Alt+Enter` | Það sem þjónninn býður að gera hér -- laga vandamálið undir bendlinum, taka til í innflutningi -- í glugga; veldu eitt til að framkvæma það |

Það sem þetta breytir er breytt í ritlinum, aldrei beint á disknum: skrá sem breytingin nær til og er ekki opin er
opnuð í sínum eigin glugga, textanum breytt og hann látinn óvistaður, svo þú getir skoðað hann og vistað -- eða
afturkallað þar, eitt skref fyrir hverja skrá. Útfylling sem þarfnast innflutnings kemur með hann líka, í sama
afturköllunarskrefi.

Sumt kemur af sjálfu sér meðan þú skrifar: á eftir `.` opnast gluggi með nöfnum, og á eftir `(` birtast færibreytur
kallsins við hlið bendilsins og fylgja þér frá einni til næstu meðan þú skrifar kommurnar -- hvaða stafir gera þetta er
val þjónsins.

Þetta er allt í *Ritill > Tungumálaþjónn* og, með hægri smelli í textanum, í *Verkfæri tungumálaþjóns*, ásamt
*Vandamál...* (`Ctrl+Alt+P`), sem telur upp öll vandamál í glugga til að velja eitt úr. Að láta músina hvíla á
undirstrikuðu orði sýnir líka skilaboð þess. `Ctrl+Shift+I` og `Ctrl+Shift+Space` ná aðeins til Navigator í útstöð
sem talar kitty-lyklaborðssamskiptaregluna; annars skaltu nota valmyndina.

Valkosturinn er slökktur fyrir nýjan ritil; *Tungumálaþjónn* í *Valkostir > Uppsetning > Ritill/Skoðari* kveikir á
honum fyrir alla. Hvaða þjónn keyrir fyrir hvaða skrá er `lsp.ini`, við hlið `navigator.ini`, sem *Valkostir > Breyta
tungumálaþjónaskrá* opnar:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Hver kafli er [skráargríma](panels.md#skráamynstur); fyrsti sem passar við skrána velur þjóninn.
- `command` er skipanalína þjónsins. Tómt, eða `none`, þýðir enginn þjónn fyrir þær skrár.
- `language` er heiti málsins eins og þjónar þekkja það.
- `roots` nefnir skrárnar eða möppurnar sem marka efstu möppu verkefnis, leitað frá möppu skrárinnar upp á við.
  Þjónn er ræstur einu sinni fyrir hvert verkefni og deilt af hverri skrá í því, og stöðvaður mínútu eftir að síðustu
  skránni hans er lokað.

Skráin telur upp algengu þjónana: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` og `jdtls`. Þeir eru ekki hluti af Navigator: settu upp þá sem þú
vilt. Sá sem er ekki uppsettur er nefndur einu sinni, þegar skrá biður fyrst um hann. Aðeins skrár á disknum eru
opnaðar á þjóni; skrá á fjarlægu drifi eða í safnskrá er breytt eins og áður.

## Verkefni

![Verkefni: tré möppunnar til vinstri, tvær skrár í flipum og texti þeirrar seinni](shots/project.svg)

*Skrá > Verkefni > Opna...* velur möppu úr [tré](trees.md#skipta-um-möppu) og opnar hana sem verkefni: ritilglugga með
skrám möppunnar í tré til vinstri og flipa fyrir hverja opna skrá fyrir ofan textann. Mappan getur verið á disknum eða
hvar sem spjald nær til, svo sem á SFTP-netþjóni, í safnskrá eða í gámi; skrá af öðru drifi er sótt og sett aftur
þegar þú vistar hana, eins og `F4` gerir þar.

| Lykill eða mús | Hvað það gerir |
|---|---|
| `Enter` eða tvísmellur á skrá í trénu | Opna hana í flipa, eða sækja flipa hennar fram |
| `Enter` á möppu, `+`, `-` | Opna eða loka greininni |
| `Alt+F1` | Færa milli trésins og textans |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Næsti flipi, sá á undan |
| Smellur á flipa | Sýna skrá hans |
| Smellur á `×` flipa | Loka honum; hann spyr fyrst ef textanum var breytt |
| Að draga flipa | Færa hann eftir borðanum |
| Hægri smellur á flipa | *Loka*, *Loka öllum*, *Loka hinum* |
| Að draga línuna milli trésins og textans | Gera tréð breiðara eða mjórra; tvísmellur setur það aftur |
| `Ctrl+R`, `Ctrl+H` í trénu | Lesa tréð aftur; sýna eða fela punktaskrár |

Hver flipi heldur sínum eigin bendli, blokk, merkjum og afturköllun, og `F2`, leit og valmyndin *Ritill* verka á flipann
sem er sýndur. `Ctrl+F2` vistar hvern breyttan flipa. Að loka glugganum spyr um hverja breytta skrá í röð.

*Skrá > Verkefni > Listi...* telur upp verkefnin sem voru opnuð áður, það nýjasta fyrst, eins og listi yfir skrár sem
hefur verið breytt áður gerir (`Space` festir eitt, `Delete` gleymir því). Verkefni opnast aftur eins og þú skildir við
það: flipar þess, sá sem er sýndur, staður hverrar skrár, breidd trésins og opnar greinar þess. Síðustu fimm verkefnin
sem voru opnuð eru einnig talin upp aftast í valmyndinni *Verkefni* sjálfri, númeruð `1` til `5`.
