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
