# Peržiūra

`F3` parodo failą po žymekliu jo nekeisdamas. Jis atsidaro iškart, kad ir koks didelis būtų failas.

![Peržiūra, atvėrusi Python failą: tekstas nuspalvintas, vieta faile rodoma apatiniame rėmelyje](shots/viewer.svg)

## Klavišai

| Klavišas | Ką daro |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Slinkti |
| `F2` | Laužyti ilgas eilutes arba nebelaužyti |
| `F4` | Perjungti tekstą, hex ir iškeltį |
| `F5` | Eiti į adresą |
| `F6` | Pakeisti simbolių filtrą |
| `F7` | Ieškoti; `Shift+F7` ieško dar kartą, `Ctrl+F7` atgal |
| `Shift+F3` | Rodyti Markdown, HTML ar panašų failą atvaizduotą arba jo pirminį tekstą |
| `Shift+F4` | Redaguoti failą |
| `Shift+F5` | Įrašyti failą kitu vardu |
| `Shift+F6` | Pasirinkti koduotę, kuria skaitomas tekstas |
| `Ctrl+T` | Sekti augančio failo pabaigą |
| `Ctrl+G` | Rodyti tik eilutes, atitinkančias tekstą |
| `Alt+PgDn` | Parodyti anksčiau peržiūrėtų failų sąrašą |
| `Esc`, `F3` | Uždaryti peržiūrą |

![Tas pats failas hex režimu: poslinkis, baitai ir jų simboliai](shots/viewer-hex.svg)

Tos pačios komandos yra meniu *Peržiūra*, kuris meniu juostoje matomas, kol atvira peržiūra.

Hex režimu galima keisti baitus: renkite hex skaitmenis ant jų arba paspauskite `Tab` ir renkite simbolius.
`Shift+F2` įrašo pakeitimus į failą.

## Failo atvėrimas

| Klavišas ar punktas | Ką daro |
|---|---|
| `F3`, *Failas > Peržiūra > Kaip yra* | Peržiūri failą po žymekliu taip, kaip jo rūšiai geriausiai tinka, žr. toliau |
| `Alt+F3`, *Failas > Peržiūra > Alternatyvi peržiūra* | Peržiūri Navigator peržiūra, niekada ne kaip lentelę, archyvą ar `viewers.ini` nurodyta programa |
| *Failas > Peržiūra > Kaip tekstas*, *Kaip hex* | Atveria peržiūrą teksto arba hex režimu |
| *Failas > Peržiūra > Kaip duomenų bazė* | Atveria dBase ar SQLite failą kaip [lentelę](#lentelės), kad ir kaip jis vadintųsi |
| *Failas > Peržiūra > Kaip skaičiuoklė* | Atveria CSV ar TSV failą kaip lentelę |
| *Failas > Peržiūra > Atverti* | Peržiūri jūsų pasirinktą failą [failų lange](dialogs.md#failo-pasirinkimas), failų tvarkytuvė nereikalinga |
| `Alt+PgDn` | Peržiūri failą iš anksčiau peržiūrėtų failų sąrašo |

`F3` atveria dBase, SQLite ar CSV failą kaip lentelę, o archyvo vidų -- kaip `Enter`. Kitu atveju, jei
`viewers.ini` šiam failui nurodo programą, failą rodo ta programa ([failų susiejimai](user-menu.md#failų-susiejimai)),
o jei ne -- Navigator peržiūra. Kai nustatymų puslapyje [Sistema](settings.md#sistema) išjungta
*Vidinė peržiūra*, `F3` paleidžia `viewers.ini` programą, o jei jos nėra -- `$PAGER`.

`F3` ant katalogo suskaičiuoja visko, kas jame yra, dydį.

## Ką rodo ypatingai

Kai kurie failai rodomi ne kaip jų tekstas. `Shift+F3` arba *Peržiūra > Žymėjimo rodinys* perjungia tarp
to ir paties failo teksto; žyma apatiniame rėmelyje, pavyzdžiui, `{Markdown}`, būna perbraukta, kol matote
tekstą, o spustelėjus ją irgi perjungiama.

![Markdown failas, parodytas kaip puslapis: pabrauktas antraštė, pastraipa, sąrašas su ženkleliais ir lentelė, o apatiniame rėmelyje {Markdown}](shots/markup-view.svg)

- **Markdown ir HTML** rodomi kaip puslapis: antraštės, sąrašai, lentelės, citatos ir kodo
  blokai sudėlioti, o pastraipos išlygiuotos pagal lango plotį. Jūsų terminalas gali atverti puslapyje esančią
  nuorodą. Ieškant su `F7` ieškoma paties failo teksto ir vieta rodoma puslapyje.
- Su [papildiniu](plugins.md) *documents* kaip puslapis rodomi ir **reStructuredText, EPUB, Word ir OpenDocument failai**, o **PDF**
  rodomas kaip jo tekstas, puslapis po puslapio: paveikslėliai jame praleidžiami, o `F7` PDF teksto neranda, nes jis
  supakuotas failo viduje.
- **ANSI menas** (`.ans`) piešiamas jo paties spalvomis, kaip jį piešė DOS ekranas ar BBS: 437 kodų lentelės blokai
  ir linijos, šešiolika VGA spalvų ir žymeklio judesiai. `Shift+F3` vietoj to rodo jo valdymo kodus.
- **Paveikslėlis** piešiamas kaip paveikslėlis terminale, kuris tai moka, per kitty grafikos protokolą arba
  sixel. Daugumai paveikslėlių rūšių reikia Python paketo Pillow (`pip install navigator-fm[images]`);
  be jo piešiamas tik PNG kitty terminale. Kitur rodomi paveikslėlio baitai. `--graphics` [komandų
  eilutėje](command-line.md#spalvos-ir-simboliai) nurodo, ką terminalas moka, kai jo paklausti nepavyksta.
- **JSON, YAML, TOML, XML ir ypatybių sąrašai** atsidaro kaip tekstas, o `Shift+F3` parodo juos kaip [duomenų
  medį](#duomenų-medis).
- **dBase, SQLite ir CSV failai** atsidaro kaip įrašų [lentelė](#lentelės) atskirame lange.

Failas, didesnis nei 4 MB, o paveikslėlis, didesnis nei 64 MB, rodomas kaip tekstas. Nustatymai
[Peržiūros tipai](settings.md#peržiūros-tipai) nurodo, kurios rūšys rodomos ypatingai ir pagal kokias failų kaukes.

## Greita peržiūra

`Ctrl+Q` parodo failą po žymekliu kito skydelio vietoje ir seka žymeklį, jam judant. `Tab` perkelia
klaviatūrą į rodinį, kur veikia peržiūros klavišai.

![Greita peržiūra dešiniojo skydelio vietoje: LICENSE failo, esančio po kairiojo skydelio žymekliu, tekstas](shots/quick-view.svg)

## Paieška

`F7` ieško faile. `Shift+F7` ieško dar kartą, o `Ctrl+F7` ieško atgal.

![Peržiūros paieškos langas: tekstas, tas pats tekstas kaip hex baitai, parinktys ir kryptis](shots/viewer-find.svg)

- *Ieškoti* yra ieškomas tekstas. *Hex* yra ta pati paieška, užrašyta baitais hex skaitmenimis; rinkite
  toje eilutėje, kuri labiau tinka tam, ko ieškote.
- *Raidžių dydis* skiria didžiąsias raides nuo mažųjų.
- *Ištisi žodžiai* praleidžia tekstą, kai jis yra ilgesnio žodžio dalis.
- *Kryptis*: *Į priekį* -- failo pabaigos link, arba *Atgal* -- jo pradžios link.

Didelio failo paieška rodo eigą, o *Stabdyti*, `Esc` ar `Enter` ją nutraukia.

## Eiti į adresą

`F5` hex režimu paprašo *Adresas*, vietos faile, užrašytos hex, ir parodo failą nuo jos.

## Eilučių filtravimas

`Ctrl+G` arba *Peržiūra > Filtruoti eilutes* rodo tik eilutes, kuriose yra tekstas.

![Langas Eilučių filtravimas: tekstas error ir parinktys Reguliarusis reiškinys, Raidžių dydis ir Invertuoti](shots/filter-lines.svg)

- *Reguliarusis reiškinys* tekstą laiko reguliariuoju reiškiniu.
- *Raidžių dydis* skiria didžiąsias raides nuo mažųjų.
- *Invertuoti (neatitinkančios eilutės)* rodo eilutes, kuriose jo nėra.

## Duomenų medis

`Shift+F3` ant JSON, YAML, TOML, XML ar ypatybių sąrašo failo parodo jo duomenis kaip medį, o dar kartą
paspaudus `Shift+F3` grįžtama prie teksto. Apatinė eilutė yra mazgo po žymekliu kelias.

![JSON failo duomenų medis: jo raktai ir reikšmės, išskleistos šakos panels ir servers, o apačioje .panels, mazgo po žymekliu kelias](shots/data-tree.svg)

| Klavišas | Ką daro |
|---|---|
| `F7` | Ieškoti raktų ir reikšmių; `Shift+F7` ieško dar kartą |
| `Ctrl+S` | Rasti raktą jį renkant |
| `Ctrl+Ins` | Nukopijuoti mazgo kelią į iškarpinę |
| `Ctrl+Shift+C` | Nukopijuoti mazgo reikšmę į iškarpinę |
| `Shift+F4` | Redaguoti failą |
| `Esc` | Uždaryti langą |

Meniu *Duomenys* turi tas pačias komandas ir *Išskleisti viską*.

## Paieška lentelėje

`F7` lentelėje ieško įrašuose teksto. `Shift+F7` kartoja paiešką.

- *Ieškomas tekstas* yra tekstas, kurio ieškoma.
- *Raidžių dydis* skiria didžiąsias raides nuo mažųjų.
- *Apimtis*: *Žymeklio lauke* ieškoma tik stulpelyje, kuriame yra žymeklis, *Visuose laukuose* -- kiekviename stulpelyje.
- *Kryptis*: *Į priekį* -- nuo žymeklio paskutinio įrašo link, *Atgal* -- pirmojo įrašo link, arba *Visa apimtis*
  -- nuo pirmojo įrašo.

## Lentelės

dBase, SQLite ar CSV failas atsidaro kaip įrašų lentelė.

![CSV failas kaip lentelė: antraštės eilutė su penkiais stulpeliais ir aštuoni įrašai, o apatiniame rėmelyje 1/8](shots/table-view.svg)

- `F2` parodo lentelės struktūrą: jos laukus ir jų tipus.
- `F3` ant memo lauko parodo memo tekstą lange, kuriame veikia peržiūros klavišai.
- `F6` SQLite faile paprašo užklausos. Vykdoma tik skaitanti užklausa; failas niekada nekeičiamas.
- `Shift+F6` CSV ar TSV faile nustato, kaip jis skaidomas į langelius: *Skirtukas* (*Kablelis*, *Kabliataškis*,
  *Tabuliacija*, *Vertikalus brūkšnys* arba *Kita* su šalia įvestu simboliu), ar *Pirma eilutė yra antraštė*, ir
  *Koduotė*.
