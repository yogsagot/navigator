# Redaktorius

`F4` atveria po žymekliu esantį failą redaktoriuje. Kiekviena komanda yra ir meniu *Redaguoti*, kuris meniu juostoje
rodomas, kol atvertas redaktorius.

![Redaktorius su Python failu: tekstas nuspalvintas, o apatiniame rėmelyje eilutė, stulpelis, eilutės pabaiga ir koduotė](shots/editor.svg)

## Klavišai

| Klavišas | Ką daro |
|---|---|
| `F2` | Įrašyti |
| `Shift+F2` | Įrašyti kitu pavadinimu |
| `Ctrl+F4` | Užverti redaktorių; jei tekstas buvo pakeistas, pirma paklausia |
| `Alt+Backspace` | Atšaukti veiksmą |
| `Alt+Shift+Backspace` | Pakartoti atšauktą veiksmą |
| `Ctrl+Y` | Ištrinti eilutę |
| `Ctrl+Backspace` | Ištrinti žodį kairėje |
| `Ctrl+N` | Įterpti eilutę |
| `F7`, `Ctrl+F7` | [Paieška ir keitimas](#paieška-ir-keitimas) |
| `Alt+G` | [Eiti į eilutę](#eiti-į-eilutę) |
| `Alt+PgUp` | Anksčiau redaguotų failų sąrašas |

## Failo atvėrimas

| Klavišas ar punktas | Ką atveria |
|---|---|
| `F4` | Po žymekliu esantį failą |
| `Alt+F4`, `Ctrl+K`, *Failas > Keisti > Alternatyvus redagavimas* | Po žymekliu esantį failą kitame redaktoriuje: žr. žemiau |
| `Shift+F4`, *Failas > Keisti > Redaguoti naują failą* | Failą, kurį nurodote [failo dialoge](dialogs.md#failo-pasirinkimas). Dar neegzistuojantis pavadinimas sukuriamas įrašant |
| *Failas > Keisti > Atverti* | Failą, kurį pasirenkate failo dialoge, failų tvarkytuvės nereikia. Dar neegzistuojantis pavadinimas sukuriamas įrašant |
| `Alt+PgUp` | Failą iš anksčiau redaguotų failų sąrašo |

`F4` naudoja Navigator redaktorių, o *Alternatyvus redagavimas* -- kitą programą: tą, kurią failui nurodo
`editors.ini` ([failų susiejimai](user-menu.md#failų-susiejimai)), o jei jos nėra, terminale įdiegtų redaktorių, tokių
kaip `vim` ar `nano`, sąrašą; pasirinktasis veikia savo lange. Kai [Sistema](settings.md#sistema) nustatymų puslapyje
nepažymėta *Vidinis redaktorius*, abu klavišai pasikeičia vietomis: `F4` paleidžia `editors.ini` programą, o jei jos
nėra -- `$EDITOR`, o *Alternatyvus redagavimas* naudoja Navigator redaktorių. `Ctrl+K` yra todėl, kad daugelis langų
tvarkytuvių uždaro terminalą paspaudus `Alt+F4`.

`F4` ant katalogo atveria jo [failo atributus](file-operations.md#failo-atributai).

Anksčiau redaguotas failas atsiveria ten, kur jį palikote.

## Blokai ir iškarpinė

Norėdami pažymėti bloką, judindami žymeklį laikykite `Shift` arba tempkite pelę.

| Klavišas | Ką daro |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Kopijuoti bloką |
| `Shift+Del`, `Ctrl+X` | Iškirpti bloką |
| `Shift+Ins`, `Ctrl+V` | Įdėti |
| `Ctrl+Del` | Ištrinti bloką |
| `Alt+Shift+I`, `Alt+Shift+O` | Padidinti ir sumažinti bloko įtrauką |
| `Alt+Shift+U`, `Alt+Shift+L` | Bloką paversti didžiosiomis, mažosiomis raidėmis |
| `Alt+T` | Surikiuoti bloko eilutes |
| `Alt+H` | Paslėpti arba rodyti bloką |

[Kopijavimas ir įdėjimas](clipboard.md) paaiškina, kurie kopijavimo ir įdėjimo klavišai kuriame terminale veikia.

Submeniu *Parinktys* perjungia šio lango elgseną, pavyzdžiui, automatinę įtrauką, eilučių numerius ir sintaksės
paryškinimą. Su kuo pradeda naujas redaktorius, nustatoma [Redaktorius/peržiūra](settings.md#redaktoriusperžiūra) nustatymų
puslapyje.

## Paieška ir keitimas

`F7` ieško teksto, o `Ctrl+F7` jį pakeičia. `Shift+F7` pakartoja paskutinę paiešką, įskaitant keitimą.

Dialogas atsiveria su spėjimu, ko ieškote: pažymėtu tekstu, jei jis vienoje eilutėje, kitaip žodžiu po žymekliu.

![Redaktoriaus keitimo dialogas: ieškomas tekstas, naujas tekstas, parinktys, kryptis, apimtis ir pradžia](shots/editor-replace.svg)

- *Tekstas* yra ieškomas tekstas. `Down` šioje eilutėje atveria ankstesnių paieškų istoriją.
- *Naujas*, keičiant, yra tai, kas dedama vietoj jo.

### Parinktys

- *Raidžių dydis* skiria didžiąsias raides nuo mažųjų.
- *Tik visi žodžiai* praleidžia atitikmenį, kuris yra ilgesnio žodžio dalis.
- *Klausti keičiant* paklausia prieš kiekvieną keitimą: *Taip*, *Ne*, *Visus* šiam ir visiems vėlesniems arba
  *Atšaukti*.

### Kur ieškoti

- *Kryptis*: *Į priekį* teksto pabaigos link arba *Atgal* jo pradžios link.
- *Apimtis*: *Visur* ieško visame tekste, *Pažymėtas tekstas* -- tik pažymėtame bloke.
- *Pradžia*: *Visa apimtis* pradeda nuo apimties pradžios, *Nuo žymeklio* -- nuo žymeklio.

### Keitimas

*OK* pakeičia pirmą atitikmenį. *Keisti visus* pakeičia kiekvieną ir pasako, kiek jų pakeista. Kiekvieną keitimą galima
atšaukti atskirai.

### Paieškos juosta

`Ctrl+F` ir `Ctrl+R` atveria juostą redaktoriaus lango viduje vietoj dialogo. Ji ieško jums renkant, nušviečia
kiekvieną atitikmenį ekrane ir gali ieškoti pagal reguliarųjį reiškinį.

## Eiti į eilutę

![Dialogas Eiti į eilutę su 120, paskutiniu surinktu numeriu, eilutėje](shots/go-to-line.svg)

`Alt+G` paprašo eilutės numerio ir perkelia žymeklį į tą eilutę. Eilutės skaičiuojamos nuo 1. Dialogas atsiveria su
paskutiniu jūsų surinktu numeriu.

## Paraštės

![Dialogas Paraštės: kairioji paraštė 0, dešinioji paraštė 72 ir pastraipos įtrauka 4](shots/margins.svg)

*Redaguoti > Pastraipa > Paraštės* nustato tris skaičius, tarp kurių formatuojama pastraipa. Jie taikomi tik šiam
redaktoriaus langui; pradinės reikšmės imamos iš redaktoriaus sąrankos.

- *Kairė paraštė* yra stulpelis, nuo kurio prasideda kiekviena eilutė.
- *Dešinė paraštė* yra paskutinis stulpelis, kurį eilutė gali pasiekti.
- *Pastraipa* yra stulpelis, nuo kurio prasideda pirma pastraipos eilutė.

Norėdami suformatuoti pastraipą, pažymėkite ją kaip bloką ir paspauskite `Alt+J` išlyginimui abipus, `Alt+L` --
lygiuoti pagal kairę paraštę, `Alt+R` -- pagal dešinę arba `Alt+C` -- centruoti. Visas blokas laikomas viena
pastraipa.

## Sintaksės paryškinimas

Redaktorius ir peržiūra nuspalvina programos, tinklalapio, konfigūracijos failo ir daugelio kitų tekstą pagal tai, kuo
kiekviena dalis yra. Kokį spalvinimą failas gauna, nusprendžiama pagal jo pavadinimą faile `highlight.ini`, o
scenarijui be žinomo plėtinio -- pagal pirmą eilutę, pavyzdžiui, `#!/bin/sh`: *Parinktys > Redaguoti paryškinimo
failą* atveria tą failą redaktoriuje.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Kiekvienas skyrius yra [failų kaukė](panels.md#failų-kaukės). Pirmasis skyrius, atitinkantis failą ir nurodantis
  `lexer`, parenka kalbą; failą, kurio nepaima joks skyrius, Pygments bando atspėti pats.
- `lexer` nurodo kalbą taip, kaip ją vadina Pygments (`python3 -m pygments -L lexers` išvardija jas). `none` nieko
  nespalvina; `auto` leidžia Pygments spėti pagal pavadinimą ir turinį.
- Skyrius gali nustatyti ir tų failų redaktoriaus parinktis tokiais pavadinimais, kokius jos turi `navigator.ini`
  skyriuje `[editor]`: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`, `right_margin`,
  `line_ending` ir kitos. Kiekviena imama iš pirmo atitinkančio skyriaus, kuris ją nustato. Paties failo komentarai
  išvardija jas visas. Anksčiau redaguotas failas pasilaiko parinktis, su kuriomis buvo palikta.

Vienam langui *Redaguoti > Failo tipas* (`Ctrl+Shift+H`) parenka kitą kalbą, o *Redaguoti > Parinktys > Sintaksės
paryškinimas* išjungia ir įjungia spalvinimą. Spalvos yra temos.

## Padalyta peržiūra

*Redaguoti > Parinktys > Padalyta peržiūra* (`Ctrl+Shift+P` arba `‖` apatiniame rėmelyje) rodo Markdown ar HTML failą
atvaizduotą dešinėje nuo jo teksto, kaip jį rodo `F3` [žymėjimo vaizdas](viewer.md#ką-rodo-ypatingai), ir
atnaujina pagal tai, ką renkate. Atvaizduota pusė seka tekstą: jos viršus yra ta dalis, kurioje yra pirma ekrane
matoma teksto eilutė. Tempkite liniją tarp abiejų pusių, kad padarytumėte kurią nors platesnę; dukart spustelėjus
jos vėl padalijamos po lygiai. Kitiems failams punktas pilkas. Failas vėl atsiveria su padalijimu, kaip jį palikote.

![Redaktorius su Markdown failu: tekstas kairėje, tie patys užrašai atvaizduoti dešinėje](shots/editor-preview.svg)

## Kalbos serveriai

Kalbos serveris yra programa, suprantanti vieną kalbą -- Python, C, Rust, Go, TypeScript ir kitas -- ir sakanti, kas
tekste negerai, kol jis rašomas. Kai įjungta *Redaguoti > Parinktys > Kalbos serveris*, redaktorius atveria tekstą
serveryje, skirtame to tipo failui, siunčia jam tai, ką renkate, ir pabraukia tai, apie ką praneša serveris. Kai
įjungta *Eilučių numeriai*, žymė šalia numerio rodo eilutę: klaidą, įspėjimą ar pastabą.

Serveris žino ir tekste esančius pavadinimus: kur kiekvienas apibrėžtas, kur naudojamas ir kas jis yra.

| Klavišas | Ką daro |
|---|---|
| `Alt+Down` | Eiti prie kitos problemos, ratu iki pirmos; jos pranešimas parodomas pakeliui |
| `Alt+Up` | Eiti prie ankstesnės |
| `F12` | Eiti ten, kur apibrėžtas pavadinimas po žymekliu, atveriant jo failą, jei jis kitas -- projekte, projekto lango kortelėje; kelios vietos siūlomos dialoge |
| `Shift+F12` | Visos vietos, kuriose naudojamas pavadinimas po žymekliu, dialoge; pasirinkite vieną, kad eitumėte prie jos |
| `Ctrl+Alt+Left` | Grįžti ten, iš kur paimtas paskutinis `F12` ar nuoroda; dar kartą -- į ankstesnę vietą |
| `Ctrl+Shift+I` | Ką serveris sako apie pavadinimą po žymekliu -- jo tipą, dokumentaciją -- šalia jo iki kito klavišo |
| `Ctrl+Space` | Pavadinimai, kurie gali būti prie žymeklio, dialoge po juo; renkant sąrašas siaurėja, `Enter` įdeda pasirinktą vietoj pradėto pavadinimo. Vienintelis įdedamas iškart |
| `Ctrl+Shift+Space` | Iškvietimas, kuriame yra žymeklis: jo parametrai, renkamas parametras išskirtas |
| `Ctrl+Alt+L` | Išdėstyti tekstą taip, kaip tai daro serveris: įtraukas, tarpus, eilučių lūžius. Pažymėjus bloką -- tik jo eilutes, jei serveris gali |
| `Shift+F6` | Pervadinti pavadinimą po žymekliu: paklausia naujo pavadinimo, tada pakeičia jį visur, kur naudojamas |
| `Alt+Enter` | Ką serveris siūlo čia padaryti -- ištaisyti problemą po žymekliu, sutvarkyti importus -- dialoge; pasirinkite vieną, kad tai atliktumėte |

Tai, ką šie veiksmai keičia, keičiama redaktoriuje, niekada ne tiesiai diske: failas, kurį pakeitimas pasiekia ir
kuris neatvertas, atveriamas atskirame lange, tekstas pakeičiamas ir paliekamas neįrašytas, kad galėtumėte jį
apžiūrėti ir įrašyti -- arba ten atšaukti, po vieną žingsnį kiekvienam failui. Užbaigimas, kuriam reikia importo,
atneša ir jį, tame pačiame atšaukimo žingsnyje.

Dalis vyksta savaime, jums renkant: po `.` atsiveria pavadinimų dialogas, o po `(` iškvietimo parametrai parodomi
šalia žymeklio ir seka jus nuo vieno prie kito, kai renkate kablelius -- kurie simboliai tai daro, parenka serveris.

Visa tai yra *Redaguoti > Kalbos serveris* ir, spustelėjus dešinįjį pelės mygtuką tekste, *Kalbos serverio įrankiai*,
kartu su *Problemos...* (`Ctrl+Alt+P`), kuris dialoge išvardija visas problemas, kad pasirinktumėte vieną. Užvedus
pelę ant pabraukto žodžio taip pat parodomas jo pranešimas. `Ctrl+Shift+I` ir `Ctrl+Shift+Space` Navigator pasiekia
tik terminale, kalbančiame kitty klaviatūros protokolu; kitur naudokite meniu.

Naujam redaktoriui parinktis išjungta; *Kalbos serveris* per *Parinktys > Konfigūracija > Redaktorius/peržiūra*
įjungia ją kiekvienam. Kuris serveris veikia kuriam failui, nurodo `lsp.ini` šalia `navigator.ini`, kurį atveria
*Parinktys > Redaguoti kalbos serverių failą*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Kiekvienas skyrius yra [failų kaukė](panels.md#failų-kaukės); pirmasis, atitinkantis failą, parenka serverį.
- `command` yra serverio komandų eilutė. Tuščia arba `none` reiškia, kad tiems failams serverio nėra.
- `language` yra kalbos pavadinimas, kokį žino serveriai.
- `roots` nurodo failus ar aplankus, žyminčius projekto viršutinį aplanką; ieškoma nuo failo aplanko aukštyn.
  Serveris paleidžiamas vieną kartą kiekvienam projektui, dalijamas visų jame esančių failų ir sustabdomas praėjus
  minutei po paskutinio jo failo uždarymo.

Faile išvardyti įprasti serveriai: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` ir `jdtls`. Jie nėra Navigator dalis: įdiekite tuos, kurių norite.
Neįdiegtas serveris paminimas vieną kartą, kai failas jo pirmą kartą paprašo. Serveryje atveriami tik diske esantys
failai; failas nuotoliniame įrenginyje ar archyve redaguojamas kaip anksčiau.

## Projektai

![Projektas: jo aplanko medis kairėje, du failai kortelėse ir antrojo tekstas](shots/project.svg)

*Failas > Projektai > Atverti...* pasirenka aplanką [medyje](trees.md#katalogo-keitimas) ir atveria jį kaip projektą:
redaktoriaus langą su aplanko failais medyje kairėje ir kiekvieno atverto failo korte virš teksto. Aplankas gali būti
diske arba bet kur, kur pasiekia skydelis, pavyzdžiui, SFTP serveryje, archyve ar konteineryje; failas iš kito
įrenginio atsiunčiamas ir įrašant padedamas atgal, kaip daro `F4` ten.

| Klavišas ar pelė | Ką daro |
|---|---|
| `Enter` arba dvigubas spustelėjimas ant failo medyje | Atverti jį kortelėje arba iškelti jo kortelę į priekį |
| `Enter` ant katalogo, `+`, `-` | Atverti ar užverti šaką |
| `Alt+F1` | Persijungti tarp medžio ir teksto |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Kita kortelė, ankstesnė kortelė |
| Spustelėjimas ant kortelės | Rodyti jos failą |
| Spustelėjimas ant kortelės `×` | Užverti ją; jei tekstas buvo pakeistas, pirma paklausia |
| Kortelės tempimas | Perkelti ją juostoje |
| Dešinysis spustelėjimas ant kortelės | *Užverti*, *Užverti visas*, *Užverti kitas* |
| Linijos tarp medžio ir teksto tempimas | Medį padaryti platesnį ar siauresnį; dukart spustelėjus grąžinama |
| `Ctrl+R`, `Ctrl+H` medyje | Perskaityti medį iš naujo; rodyti ar slėpti failus, prasidedančius tašku |

Kiekviena kortelė turi savo žymeklį, bloką, žymes ir atšaukimo istoriją, o `F2`, paieška ir meniu *Redaguoti* veikia
rodomai kortelei. `Ctrl+F2` įrašo kiekvieną pakeistą kortelę. Užveriant langą pakeisti failai klausiami paeiliui.

*Failas > Projektai > Sąrašas...* išvardija anksčiau atvertus projektus, naujausius pirma, kaip tai daro anksčiau
redaguotų failų sąrašas (`Space` prisega, `Delete` pamiršta). Projektas vėl atsiveria, kaip jį palikote: jo
kortelės, rodomoji, kiekvieno failo vieta, medžio plotis ir jo atvertos šakos. Penki paskutiniai atverti projektai
išvardyti ir paties meniu *Projektai* gale, sunumeruoti `1` iki `5`.
