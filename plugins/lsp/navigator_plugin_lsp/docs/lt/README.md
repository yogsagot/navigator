# Kalbos serveriai

Kalbos serveris yra programa, suprantanti vieną kalbą -- Python, C, Rust, Go, TypeScript ir kitas -- ir sakanti, kas
tekste negerai, kol jis rašomas. Kai įjungta *Redaguoti > Parinktys > Kalbos serveris*, redaktorius atveria tekstą
serveryje, skirtame to tipo failui, siunčia jam tai, ką renkate, ir pabraukia tai, apie ką praneša serveris. Kai
įjungta *Eilučių numeriai*, žymė šalia numerio rodo eilutę: klaidą, įspėjimą ar pastabą.

Serveris žino ir tekste esančius pavadinimus: kur kiekvienas apibrėžtas, kur naudojamas ir kas jis yra.

| Klavišas | Ką daro |
|---|---|
| `Alt+Down` | Eiti prie kitos problemos, ratu iki pirmos; jos pranešimas parodomas pakeliui |
| `Alt+Up` | Eiti prie ankstesnės |
| `F12` | Eiti ten, kur apibrėžtas pavadinimas po žymekliu, atveriant jo failą, jei jis kitas -- projekte (papildinys *projects*), projekto lango kortelėje; kelios vietos siūlomos dialoge |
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

Naujam redaktoriui parinktis išjungta; *Kalbos serveris* per *Parinktys > Nustatymai > Kalbos serveris*
įjungia ją kiekvienam. Kuris serveris veikia kuriam failui, nurodo `lsp.ini` šalia `navigator.ini`, kurį atveria
*Parinktys > Redaguoti kalbos serverių failą*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Kiekvienas skyrius yra [failų kaukė](../panels.md#failų-kaukės); pirmasis, atitinkantis failą, parenka serverį.
- `command` yra serverio komandų eilutė. Tuščia arba `none` reiškia, kad tiems failams serverio nėra.
- `language` yra kalbos pavadinimas, kokį žino serveriai.
- `roots` nurodo failus ar aplankus, žyminčius projekto viršutinį aplanką; ieškoma nuo failo aplanko aukštyn.
  Serveris paleidžiamas vieną kartą kiekvienam projektui, dalijamas visų jame esančių failų ir sustabdomas praėjus
  minutei po paskutinio jo failo uždarymo.

Faile išvardyti įprasti serveriai: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` ir `jdtls`. Jie nėra Navigator dalis: įdiekite tuos, kurių norite.
Neįdiegtas serveris paminimas vieną kartą, kai failas jo pirmą kartą paprašo. Serveryje atveriami tik diske esantys
failai; failas nuotoliniame įrenginyje ar archyve redaguojamas kaip anksčiau.
