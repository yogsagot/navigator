# Skydeliai

Failų tvarkytuvė rodo du skydelius greta, kiekvienas jų išvardija vieno katalogo failus. Vienas iš skydelių yra
aktyvus: jame yra žymeklio juosta, komandos veikia jo failus ir paprastai kaip vietą rezultatui siūlo kito
skydelio katalogą.

![Skydelis: pirma katalogai, paskui failai su jų dydžiais ir trys eilutės apie failą po žymekliu](shots/panel.svg)

## Judėjimas

| Klavišas | Ką daro |
|---|---|
| `Tab` | Persijungti į kitą skydelį |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Judinti žymeklį |
| `Enter` | Įeiti į katalogą ar archyvą, paleisti programą arba atverti failą |
| `Backspace`, `Ctrl+PgUp` | Pereiti į aukštesnį katalogą |
| `Ctrl+\` | Pereiti į šakninį katalogą |
| `Ctrl+R` | Dar kartą nuskaityti katalogą |
| `Alt+Backspace` | Parodyti katalogus, kuriuose buvote |
| `Alt+=` | Parodyti tą patį katalogą kitame skydelyje |
| `Ctrl+U` | Sukeisti abu skydelius vietomis |

Surinktos raidės rašomos komandų eilutėje po skydeliais; žr. [komandų eilutė](console.md).

Skydelis pats iš naujo nuskaito katalogą, kai jame kas nors pasikeičia.

## Rodiniai

`Ctrl+Y` perjungia tris skydelio rodinius:

![Skydelis detaliame rodinyje: kiekvieno failo vardas, dydis, atributai ir data stulpeliais](shots/panel-detailed.svg)

- *Paprastas*: vardai ir dydžiai.
- *Detalus*: vardai su dydžiu, atributais, savininku ir data stulpeliais. `Alt+K` parenka stulpelius.
- *Sąrašas*: vien vardai, keliais stulpeliais.

Paprastame ir detaliame rodinyje `Left` ir `Right` slenka ilgus vardus. Detaliame rodinyje spustelėjus stulpelio
antraštę rikiuojama pagal tą stulpelį, o dar kartą spustelėjus tvarka apverčiama.

`Ctrl+H` parodo arba paslepia paslėptus failus, o `Alt+I` parodo arba paslepia eilutes po sąrašu.

## Rikiavimas

`Alt+B` parenka skydelio tvarką: pagal vardą, plėtinį, dydį, laiką, atributus, savininką ar tipą, kiekvieną
bet kuria kryptimi, arba nerikiuoti. Katalogai išvardijami prieš failus.

## Failų žymėjimas

Komandos veikia pažymėtus failus arba failą po žymekliu, jei nė vienas nepažymėtas.

| Klavišas | Ką daro |
|---|---|
| `Ins` arba `Space` esant tuščiai komandų eilutei | Pažymėti failą arba nuimti žymėjimą ir nusileisti žemyn |
| `Gray +` | Pažymėti failus, atitinkančius kaukę |
| `Gray -` | Nuimti žymėjimą failams, atitinkantiems kaukę |
| `Gray *` | Apversti žymėjimą |
| `Ctrl+A` | Pažymėti viską |

Pele vidurinis mygtukas pažymi failą, o tempiant juo pažymimi visi praeiti failai. `Shift` arba `Ctrl` su kairiuoju
spustelėjimu pažymi nuo žymeklio iki spustelėtojo failo.

Eilutės po sąrašu nurodo, kiek failų pažymėta ir koks jų bendras dydis.

## Greita paieška

`Ctrl+S` pradeda paiešką pagal vardą: įveskite pirmąsias raides ir žymeklis peršoks prie pirmo jomis prasidedančio
vardo. Dar kartą paspaudus `Ctrl+S`, pereinama prie kito. `Esc` baigia paiešką; bet kuris kitas klavišas ją
baigia ir atlieka tai, ką paprastai atlieka, todėl `Enter` iškart įeina į rastą katalogą.

## Kopijavimas per iškarpinę

`Ctrl+C` nukopijuoja žymėjimą, o `Ctrl+X` jį iškerpa; `Ctrl+V` kitame kataloge įklijuoja failus ten ir klausia
taip pat, kaip [Kopijavimas ir perkėlimas](file-operations.md#kopijavimas-ir-perkėlimas). `Esc` užmiršta failus. Šie klavišai
veikia skydelį, kol komandų eilutė tuščia.

## Kita pusė

Neaktyvi pusė vietoje skydelio gali rodyti ką nors kita:

| Klavišas | Ką rodo |
|---|---|
| `Ctrl+T` | Katalogų medį |
| `Ctrl+Q` | Greitą failo po žymekliu peržiūrą |
| `Ctrl+L` | [Informaciją](#informacijos-skydelis) apie katalogą, diską ir failą po žymekliu |

Tas pats klavišas grąžina skydelį. `Ctrl+F1` ir `Ctrl+F2` paslepia kairę ir dešinę pusę, `Ctrl+P` paslepia
neaktyvią pusę, o `Alt+Left` ir `Alt+Right` perstumia skirtuką tarp pusių.

`Alt+F12` perjungia į Millerio stulpelius: eilę siaurų stulpelių, po vieną kiekvienam kelio kataloge, su tuo, kas
yra po žymekliu, peržiūra.

![Millerio stulpeliai: katalogas src, jame katalogas navkit su widget.py po žymekliu ir widget.py teksto pradžia](shots/miller.svg)

## Informacijos skydelis

`Ctrl+L` aktyvaus skydelio informaciją deda į kito skydelio vietą, o dar kartą paspaudus `Ctrl+L` skydelis
grąžinamas. Ji seka aktyvų skydelį jums judant:

![Informacijos skydelis: katalogas ir jo sumos, failas po žymekliu su tipu, dydžiu, laikais, atributais, savininku ir nuorodomis, disko dydis, laisva vieta ir etiketė bei atmintis](shots/info-panel.svg)

- katalogo vardas, kiek jame failų ir koks jų dydis;
- failas po žymekliu: jo tipas, dydis, laikai, atributai, savininkas, nuorodų skaičius ir inode. Paveikslėlis,
  garso įrašas, vaizdo įrašas, PDF ir programa gauna daugiau: dydį taškais, trukmę, srautus, puslapius arba
  bibliotekas, kurių reikia programai. Garso ir vaizdo įrašų duomenims reikia FFmpeg `ffprobe`;
- failų sistema, kurioje yra katalogas: jos dydis, laisva vieta ir įrenginys ar etiketė. Serveryje rodomas
  serveris ir ryšio būdas; archyve rodomas archyvas;
- kompiuterio atmintis, kiek dar gali naudoti programos ir kiek paima pats Navigator;
- katalogo informacijos failas `DirInfo` arba `File_ID.DIZ`, jei toks yra.

Kai viskas netelpa, `Tab` perkelia klaviatūrą į ją, kad būtų galima slinkti rodyklėmis, `PgUp` ir `PgDn`;
slenka ir pelės ratukas. Nustatymų puslapis [Info skydelis](settings.md#info-skydelis) parenka, kurios eilutės
rodomos.

## Daugiau nei viena failų tvarkytuvė

`Ctrl+F3` atveria dar vieną failų tvarkytuvės langą. Apie judėjimą tarp langų žr. [Langai](windows.md).

## Failų kaukės

Kelios dėžės priima failų kaukę. Kaukė yra vienas ar keli šablonai, atskirti `;`, kur `*` reiškia bet kokį tekstą,
o `?` bet kurį vieną simbolį. Šablonas, prasidedantis `-`, neįtraukia to, ką atitinka, o vardą nulemia
paskutinis jį atitinkantis šablonas: `*;-*.bak` yra visi failai, išskyrus atsargines kopijas.

## Skydelio parinktys

`Alt+S` arba *Skydelis > Skydelio nustatymai* nustato, kaip aktyvus skydelis išvardija failus. Tie patys pasirinkimai
visiems naujiems skydeliams yra [nustatymų](settings.md#skydelių-numatytieji) puslapyje *Skydelių numatytieji*.

- *Tvarka* parenka eiliškumą: pagal vardą, plėtinį, dydį, laiką, atributus, savininką ar tipą arba nerikiuoti.
  *Atvirkštinė tvarka* jį apverčia.
- *Katalogo ilgis* suskaičiuoja kiekvieno katalogo dydį ir jį parodo.
- *Dabartinis failas*, *Pažymėti failai*, *Sumos* ir *Laisva vieta* parenka eilutes, rodomas po sąrašu.
- *Failų paryškinimas* nuspalvina failus pagal jų tipą.
- *Vykdomieji pirma* ir *Archyvai pirma* išvardija tuos failus prieš kitus.
- *Kaukė* apriboja skydelį failais, atitinkančiais [kaukę](#failų-kaukės).

## Filtras

`Alt+Del` arba *Skydelis > Žymėjimas > Išplėstinis filtras* parenka, kuriuos failus skydelis rodo pagal jų
plėtinius. Dėžėje išvardyta `*` ir po vieną kaukę kiekvienam kataloge rastam plėtiniui.

![Dėžė Filtras: viena kaukė kiekvienam kataloge esančiam plėtiniui, dvi iš jų pažymėtos](shots/filter.svg)

- `Space` arba `Ins` pažymi kaukę ir pereina prie kitos. `+` pažymi visas, `-` nė vienos, o `*` apverčia žymes.
- *Rodyti* priverčia skydelį rodyti pažymėtas kaukes arba tą, kuri po žymekliu, jei nė viena nepažymėta.
- *Slėpti* priverčia skydelį jų nerodyti.
- *Užverti* užveria dėžę. Po *Rodyti* ir *Slėpti* ji lieka atvira, todėl galite rinktis toliau.

Pasirinkus `*`, vėl rodoma viskas.

## Failo paieška

`Alt+F7` arba *Failas > Ieškoti* ieško failų pagal vardą ir pagal tai, ką jie turi.

![Dėžė Failo paieška: failų kaukė, ieškomas tekstas, parinktys ir sritis](shots/find-file.svg)

- *Kaukė* nurodo, kokių vardų ieškoti. Paprastas žodis be `*` ir be taško randa kiekvieną juo prasidedantį vardą.
- *Tekstas* apriboja paiešką failais, kuriuose yra tas tekstas. Palikite tuščią, jei ieškoma tik pagal vardą.

### Parinktys

- *Išplėstinė paieška* taiko ir apribojimus, nustatytus mygtuku *Išplėstinė*.
- *Raidžių dydis* skiria didžiąsias raides nuo mažųjų tekste.
- *Rekursyvi paieška* ieško ir pakatalogiuose.
- *Ištisi žodžiai* praleidžia tekstą, kuris yra ilgesnio žodžio dalis.
- *Reguliarusis reiškinys* skaito tekstą kaip reguliarųjį reiškinį, ieškomą per eilutes.

### Sritis

- *Visas diskas* ieško visame diske, kuriame yra skydelis.
- *Dabartinis katalogas* ieško skydelio kataloge.
- *Visi diskai* ieško kiekviename diske.

### Rezultatai

Rasti failai išvardijami skydelyje su pavadinimu *Paieška:* ir kauke. Juos galite peržiūrėti, redaguoti,
kopijuoti ir šalinti kaip bet kuriuos kitus failus; eilutė po skydeliu nurodo, kuriame kataloge yra kiekvienas.
`Enter` ties `..` grąžina į katalogą, iš kurio ieškojote.

### Išplėstinė paieška

Mygtukas *Išplėstinė* nustato apribojimus, kurie galioja, kol pažymėta *Išplėstinė paieška*:

- *Data po* ir *Data prieš* riboja failus pagal jų pakeitimo laiką. Datos rašomos metai-mėnuo-diena, pavyzdžiui,
  `2026-01-31`.
- *Dydis viršija* ir *Dydis mažesnis* riboja juos pagal dydį.
- *Tipas* riboja juos vykdomaisiais, simbolinėmis nuorodomis, paslėptais failais, tik skaitomais failais arba
  sugadintomis nuorodomis.

*Valyti* pašalina kiekvieną apribojimą.

### Keitimas failuose

`Alt+Shift+F7` atveria tą pačią dėžę su viena papildoma eilute, *Pakeisti į*. Ji randa failus lygiai taip pat ir
kiekviename jų pakeičia tekstą.

## Sąrašo failo kūrimas

`Alt+L` arba *Skydelis > Sukurti sąrašo failą* įrašo pažymėtų failų vardus į tekstinį failą.

![Dėžė Sąrašo failo kūrimas: sąrašo vardas, kiekvieno failo veiksmas ir dvi parinktys](shots/make-list.svg)

- *Vardas* yra failas, kurį reikia įrašyti. Jei jis jau yra, jūsų klausiama, ar jį pakeisti, ar pridėti prie galo.
- *Veiksmas*, kai užpildytas, paverčia sąrašą scenarijumi: viena eilutė kiekvienam failui, o failo vardas
  įterpiamas į jūsų nurodytą tekstą. Kelios eilutės vienam failui atskiriamos `;`.
- *Įrašyti kelius į failą* įrašo kiekvieno failo visą kelią, o ne vien vardą.
- *Automatiškai nustatyti kelius* įrašo kelią tik failui, kurio nėra paties sąrašo failo kataloge.

Veiksme šie ženklai reiškia kiekvieno failo vardo dalis:

| Rašote | Tampa |
|---|---|
| `!` | Vardas be plėtinio |
| `.!` | Plėtinys su tašku |
| `!\` | Failo katalogas, pabaigoje su `/` |
| `!/` | Failo katalogas be galutinio `/` |
| `!!` | Ženklas `!` |

Veiksmui, kuriame nėra nė vieno iš jų, failo vardas pridedamas gale: `cp` tampa `cp vardas`.

## Grupės žymėjimas

`Gray +` pažymi skydelio failus, atitinkančius [failų kaukę](#failų-kaukės), o `Gray -` nuima jų žymėjimą. Jie taip
pat yra *Žymėti grupę* ir *Atžymėti grupę* meniu *Skydelis*.

![Dėžė Žymėti su failų kauke ir parinktimi Išskyrus kaukę](shots/select-group.svg)

*Išskyrus kaukę* apverčia kaukę: pažymimi arba atžymimi failai, kurių ji neatitinka.

## Stulpelių sąranka

`Alt+K` arba *Skydelis > Stulpelių sąranka* parenka, ką detalus rodinys rodo šalia kiekvieno vardo: *Dydis*,
*Atributai*, *Nuorodos*, *Savininkas* ir *Data*.

![Dėžė Stulpelių sąranka, pažymėti Dydis ir Data](shots/columns-setup.svg)

- *OK* parodo pažymėtus stulpelius.
- *Trumpas* rodo vien vardus.
- *Pilnas* rodo visus stulpelius, išskyrus *Nuorodos*.

Stulpeliai, su kuriais prasideda naujas skydelis, yra nustatymų puslapyje [Stulpeliai](settings.md#stulpeliai).

## Dublikatų paieška

*Skydelis > Rasti dublikatus* ieško skydelio kataloge ir žemiau failų su tuo pačiu turiniu ir išvardija juos
skydelyje kaip paieška.

![Dėžė Dublikatų paieška: paveikslėlių failų kaukė, mažiausias dydis ir pažymėta Ieškoti pakatalogiuose](shots/find-duplicates.svg)

- *Kaukė* parenka, kurie failai lyginami.
- *Mažiausias dydis* palieka mažesnius failus.
- *Ieškoti pakatalogiuose* ieško ir žemiau esančiuose kataloguose.

Pirmiausia rodomos grupės, kurios švaistoma daugiausia vietos, o grupės failai lieka kartu, kad ir kaip būtų
surikiuotas skydelis. Niekas nepažymima: pažymėkite nereikalingas kopijas ir pašalinkite jas `F8`. Simbolinės
nuorodos praleidžiamos, o du vieno failo kietųjų nuorodų vardai dublikatais nelaikomi.

## Komanda į skydelį

`Alt+Y` arba *Skydelis > Komanda į skydelį* vykdo apvalkalo komandą skydelio kataloge ir jos išspausdintus failus,
po vieną failo vardą eilutėje, išvardija kaip skydelio sąrašą. Ji skirta komandoms, atsakančioms į klausimą „kurie
failai?“:

![Dėžė Komanda į skydelį su įvesta git ls-files --modified](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

Komandų eilutė, prasidedanti `|`, daro tą patį be dėžės.

## Katalogų istorija

`Alt+BkSp` arba *Skydelis > Katalogų istorija* išvardija katalogus, kuriuose buvo skydeliai, paskutinis pirmas.
*Eiti* atveria katalogą po žymekliu aktyviame skydelyje, o *Šalinti įrašą* pašalina jį iš sąrašo.

![Dėžė Katalogų istorija: septyni katalogai, paskutinis aplankytas pirmas, ir mygtukai Eiti, Šalinti įrašą ir Atšaukti](shots/directory-history.svg)

## Katalogo įsiminimas

*Skydelis > Įsiminti šiam katalogui* išsaugo rikiavimo tvarką, rodinį ir failų kaukę, kuriuos skydelis rodo dabar,
ir naudoja juos, kai tik skydelis yra tame kataloge. *Ir jo pakatalogiams* rodo kiekvieną žemiau esantį katalogą
taip pat, nebent jam įsimintas atskiras nustatymas.

*Įsimintų katalogų sąrašas* parodo įsimintus katalogus. `Enter` pereina į vieną iš jų, o `Del` jį užmiršta.
