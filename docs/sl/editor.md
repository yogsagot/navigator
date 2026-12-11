# Urejevalnik

`F4` odpre datoteko pod kazalcem v urejevalniku. Vsak ukaz je tudi v meniju *Urejevalnik*, ki je v menijski vrstici,
dokler je urejevalnik odprt.

![Urejevalnik na datoteki Python: obarvano besedilo ter vrstica, stolpec, konec vrstice in kodiranje na spodnjem okvirju](shots/editor.svg)

## Tipke

| Tipka | Kaj naredi |
|---|---|
| `F2` | Shrani |
| `Shift+F2` | Shrani pod drugim imenom |
| `Ctrl+F4` | Zapre urejevalnik; če je bilo besedilo spremenjeno, najprej vpraša |
| `Alt+Backspace` | Razveljavi |
| `Alt+Shift+Backspace` | Uveljavi znova |
| `Ctrl+Y` | Izbriše vrstico |
| `Ctrl+Backspace` | Izbriše besedo na levi |
| `Ctrl+N` | Vstavi vrstico |
| `F7`, `Ctrl+F7` | [Iskanje in zamenjava](#iskanje-in-zamenjava) |
| `Alt+G` | [Skok na vrstico](#skok-na-vrstico) |
| `Alt+PgUp` | Prikaže seznam prej urejanih datotek |

## Odpiranje datoteke

| Tipka ali ukaz | Kaj odpre |
|---|---|
| `F4` | Datoteko pod kazalcem |
| `Alt+F4`, `Ctrl+K`, *Datoteka > Uredi > Drug urejevalnik* | Datoteko pod kazalcem v drugem urejevalniku: glejte spodaj |
| `Shift+F4`, *Datoteka > Uredi > Uredi novo datoteko* | Datoteko, ki jo poimenujete v [pogovornem oknu datotek](dialogs.md#izbira-datoteke). Ime, ki še ne obstaja, se ustvari ob shranjevanju |
| *Datoteka > Uredi > Odpri...* | Datoteko, ki jo izberete v pogovornem oknu datotek, upravitelj datotek ni potreben. Ime, ki še ne obstaja, se ustvari ob shranjevanju |
| `Alt+PgUp` | Datoteko s seznama prej urejanih datotek |

`F4` uporabi Navigatorjev urejevalnik, *Drug urejevalnik* pa drug program: tistega, ki ga za datoteko navaja
`editors.ini` ([povezave datotek](user-menu.md#povezave-datotek)), sicer seznam urejevalnikov, nameščenih v
terminalu, na primer `vim` ali `nano`, izbrani pa se zažene v lastnem oknu. Če je na strani
[Sistem](settings.md#sistem) nastavitev možnost *Notranji urejevalnik* odkljukana, tipki zamenjata vlogi: `F4` zažene
program iz `editors.ini`, sicer `$EDITOR`, *Drug urejevalnik* pa uporabi Navigatorjev urejevalnik. `Ctrl+K` obstaja,
ker mnogi upravitelji oken zaprejo terminal ob `Alt+F4`.

`F4` na mapi odpre njene [atribute datoteke](file-operations.md#atributi-datotek).

Datoteka, ki je bila že urejana, se odpre tam, kjer ste jo pustili.

## Bloki in odložišče

Za označitev bloka držite `Shift` med premikanjem kazalca ali vlecite z miško.

| Tipka | Kaj naredi |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Kopira blok |
| `Shift+Del`, `Ctrl+X` | Izreže blok |
| `Shift+Ins`, `Ctrl+V` | Prilepi |
| `Ctrl+Del` | Izbriše blok |
| `Alt+Shift+I`, `Alt+Shift+O` | Zamakne blok in zamik odpravi |
| `Alt+Shift+U`, `Alt+Shift+L` | Pretvori blok v velike črke, v male črke |
| `Alt+T` | Razvrsti vrstice bloka |
| `Alt+H` | Skrije ali pokaže blok |

[Kopiranje in lepljenje](clipboard.md) pojasnjuje, katere tipke za kopiranje in lepljenje delujejo v katerem
terminalu.

Podmeni *Možnosti* preklaplja obnašanje tega okna, na primer samodejni zamik, številke vrstic in barvanje sintakse.
S čim se začne nov urejevalnik, se nastavi na strani [Urejevalnik/pregledovalnik](settings.md#urejevalnikpregledovalnik)
nastavitev.

## Iskanje in zamenjava

`F7` poišče besedilo, `Ctrl+F7` ga zamenja. `Shift+F7` ponovi zadnje iskanje, vključno z zamenjavo.

Okno se odpre z ugibanjem, kaj iščete: označeno besedilo, če je v eni vrstici, sicer beseda pod kazalcem.

![Urejevalnikovo okno Zamenjaj: besedilo za iskanje, novo besedilo, možnosti, smer, obseg in izhodišče](shots/editor-replace.svg)

- *Besedilo* je besedilo, ki ga iščete. `Down` na vrstici odpre zgodovino prejšnjih iskanj.
- *Novo* je pri zamenjavi tisto, kar pride na njegovo mesto.

### Možnosti

- *Razlikuj velikost črk* loči velike črke od malih.
- *Samo cele besede* preskoči zadetek, ki je del daljše besede.
- *Vprašaj pri zamenjavi* vpraša pred vsako zamenjavo: *Da*, *Ne*, *Vse* za to in vse naslednje ali *Prekliči*.

### Kje iskati

- *Smer*: *Naprej* proti koncu besedila ali *Nazaj* proti njegovemu začetku.
- *Obseg*: *Globalno* išče po vsem besedilu, *Izbrano besedilo* samo v označenem bloku.
- *Izhodišče*: *Cel obseg* se začne na začetku obsega, *Od kazalke* pri kazalcu.

### Zamenjava

*OK* zamenja prvi zadetek. *Zamenjaj vse* zamenja vse zadetke in sporoči, koliko jih je bilo zamenjanih. Vsako
zamenjavo je mogoče razveljaviti posebej.

### Iskalna vrstica

`Ctrl+F` in `Ctrl+R` namesto pogovornega okna odpreta vrstico znotraj okna urejevalnika. Išče med tipkanjem, osvetli
vsak zadetek na zaslonu in zna iskati po regularnem izrazu.

## Skok na vrstico

![Okno Pojdi na vrstico s številom 120, ki je bilo zadnje vtipkano, v vnosni vrstici](shots/go-to-line.svg)

`Alt+G` vpraša po številki vrstice in postavi kazalec na to vrstico. Vrstice se štejejo od 1. Okno se odpre s
številom, ki ste ga vtipkali zadnjega.

## Robovi

![Okno Robovi: levi rob 0, desni rob 72 in zamik odstavka 4](shots/margins.svg)

*Urejevalnik > Odstavek > Robovi* nastavi tri števila, med katerimi deluje oblikovanje odstavkov. Veljajo samo za to
okno urejevalnika; začetne vrednosti prihajajo iz nastavitve urejevalnika.

- *Levi rob* je stolpec, v katerem se začne vsaka vrstica.
- *Desni rob* je zadnji stolpec, ki ga vrstica lahko doseže.
- *Odstavek* je stolpec, v katerem se začne prva vrstica odstavka.

Za oblikovanje odstavka ga označite kot blok in pritisnite `Alt+J` za poravnavo na obe strani, `Alt+L` za poravnavo
ob levi rob, `Alt+R` ob desni rob ali `Alt+C` za sredinsko poravnavo. Cel blok se obravnava kot en odstavek.

## Barvanje sintakse

Urejevalnik in pregledovalnik obarvata besedilo programa, spletne strani, konfiguracijske datoteke in mnogih drugih
glede na to, kaj je posamezen del. Katero barvanje datoteka dobi, določa njeno ime v `highlight.ini`, za skripto brez
znane končnice pa njena prva vrstica, na primer `#!/bin/sh`: *Možnosti > Uredi datoteko poudarjanja* odpre to
datoteko v urejevalniku.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Vsak razdelek je [maska datotek](panels.md#datotečne-maske). Prvi razdelek, ki ustreza datoteki in navaja `lexer`,
  izbere jezik; datoteko, ki je noben razdelek ne zajame, Pygments poskusi uganiti sam.
- `lexer` poimenuje jezik tako, kot ga imenuje Pygments (`python3 -m pygments -L lexers` jih našteje). `none` ne
  obarva ničesar; `auto` prepusti Pygmentsu, da ugane iz imena in vsebine.
- Razdelek lahko za te datoteke nastavi tudi možnosti urejevalnika, pod imeni, ki jih imajo v razdelku `[editor]`
  datoteke `navigator.ini`: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`, `right_margin`,
  `line_ending` in druge. Vsaka velja iz prvega ujemajočega se razdelka, ki jo nastavi. Komentarji v sami datoteki
  jih naštejejo vse. Datoteka, ki je bila že urejana, obdrži možnosti, s katerimi je bila pustena.

Za eno okno *Urejevalnik > Vrsta datoteke* (`Ctrl+Shift+H`) izbere drug jezik, *Urejevalnik > Možnosti > Poudarjanje
sintakse* pa barvanje izklopi in vklopi. Barve so barve teme.
