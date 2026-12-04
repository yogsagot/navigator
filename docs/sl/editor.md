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

## Predogled ob strani

*Urejevalnik > Možnosti > Predogled ob strani* (`Ctrl+Shift+P` ali `‖` na spodnjem okvirju) prikaže datoteko
Markdown ali HTML izrisano desno od njenega besedila, kot jo prikaže [označevalni pogled](viewer.md#kaj-prikaže-posebej)
tipke `F3`, in jo posodablja med tipkanjem. Izrisana stran sledi besedilu: njen vrh je del, v katerem je prva vrstica
besedila na zaslonu. Z vlečenjem črte med njima razširite eno ali drugo stran; dvojni klik ju spet razdeli enakomerno.
Ukaz je za druge datoteke zatemnjen. Datoteka se spet odpre z razdelitvijo, kakršno ste pustili.

![Urejevalnik na datoteki Markdown: besedilo na levi, iste zapiske izrisane na desni](shots/editor-preview.svg)

## Jezikovni strežniki

Jezikovni strežnik je program, ki razume en jezik -- Python, C, Rust, Go, TypeScript in druge -- in sporoča, kaj je
narobe z besedilom, medtem ko nastaja. Ko je *Urejevalnik > Možnosti > Jezikovni strežnik* vklopljen, urejevalnik
odpre besedilo na strežniku za njegovo vrsto datoteke, mu pošilja, kar tipkate, in podčrta, kar strežnik sporoči. Če
so vklopljene *Številke vrstic*, oznaka ob številki kaže vrstico: napako, opozorilo ali opombo.

Strežnik pozna tudi imena v besedilu: kje je vsako definirano, kje se uporablja in kaj je.

| Tipka | Kaj naredi |
|---|---|
| `Alt+Down` | Pojdi na naslednjo težavo, v krogu na prvo; njeno sporočilo se prikaže mimogrede |
| `Alt+Up` | Pojdi na prejšnjo |
| `F12` | Pojdi na mesto, kjer je definirano ime pod kazalcem; če je v drugi datoteki, jo odpre -- v projektu v zavihku okna projekta; več mest se ponudi v oknu |
| `Shift+F12` | Vsa mesta, kjer se uporablja ime pod kazalcem, v oknu; izberite eno, da greste nanj |
| `Ctrl+Alt+Left` | Vrni se tja, od koder je bil vzet zadnji `F12` ali sklic; znova za prejšnjega |
| `Ctrl+Shift+I` | Kaj strežnik pove o imenu pod kazalcem -- njegov tip, dokumentacija -- ob njem, do naslednje tipke |
| `Ctrl+Space` | Imena, ki lahko stojijo ob kazalcu, v oknu pod njim; tipkanje zoži seznam, `Enter` vstavi izbrano ime namesto začetega. Če je eno samo, se vstavi takoj |
| `Ctrl+Shift+Space` | Klic, v katerem je kazalec: njegovi parametri, tisti, ki se tipka, je poudarjen |
| `Ctrl+Alt+L` | Oblikuje besedilo, kot ga strežnik: zamike, presledke, prelome vrstic. Če je označen blok, samo njegove vrstice, če strežnik to zmore |
| `Shift+F6` | Preimenuje ime pod kazalcem: vpraša po novem imenu, nato ga zamenja povsod, kjer se uporablja |
| `Alt+Enter` | Kaj strežnik tu ponuja -- popravek težave pod kazalcem, ureditev uvozov -- v oknu; izberite eno, da se izvede |

Spremembe se naredijo v urejevalniku, nikoli neposredno na disku: datoteka, ki je sprememba doseže, pa ni odprta, se
odpre v lastnem oknu, besedilo je spremenjeno in ni shranjeno, da ga lahko pregledate in shranite -- ali tam
razveljavite, po en korak za vsako datoteko. Dopolnitev, ki potrebuje uvoz, prinese tudi tega, v istem koraku
razveljavitve.

Nekaj se zgodi samo od sebe med tipkanjem: po `.` se odpre okno z imeni, po `(` pa se ob kazalcu pokažejo parametri
klica in vam sledijo od enega do drugega, ko tipkate vejice -- kateri znaki to sprožijo, izbere strežnik.

Vse to je v meniju *Urejevalnik > Jezikovni strežnik* in z desnim klikom v besedilu v *Orodja jezikovnega strežnika*,
z ukazom *Težave...* (`Ctrl+Alt+P`), ki v oknu našteje vse težave in omogoča izbiro ene. Tudi če miško zadržite na
podčrtani besedi, se pokaže njeno sporočilo. `Ctrl+Shift+I` in `Ctrl+Shift+Space` dosežeta Navigator samo v
terminalu, ki govori protokol tipkovnice kitty; drugje uporabite meni.

Možnost je za nov urejevalnik izklopljena; *Jezikovni strežnik* v *Možnosti > Konfiguracija > Urejevalnik/pregledovalnik*
jo vklopi za vse. Kateri strežnik teče za katero datoteko, določa `lsp.ini` ob `navigator.ini`, ki ga odpre
*Možnosti > Uredi datoteko jezikovnih strežnikov*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Vsak razdelek je [maska datotek](panels.md#datotečne-maske); prvi, ki ustreza datoteki, izbere strežnik.
- `command` je ukazna vrstica strežnika. Prazna ali `none` pomeni, da za te datoteke ni strežnika.
- `language` je ime jezika, kot ga poznajo strežniki.
- `roots` našteje datoteke ali mape, ki označujejo vrhnjo mapo projekta, iskane od mape datoteke navzgor. Strežnik se
  zažene enkrat za vsak projekt, delijo ga vse datoteke v njem, ustavi pa se minuto po zaprtju zadnje datoteke.

Datoteka našteje običajne strežnike: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` in `jdtls`. Niso del Navigatorja: namestite tiste, ki jih želite.
Za strežnik, ki ni nameščen, se enkrat sporoči, ko ga datoteka prvič zahteva. Na strežniku se odprejo samo datoteke
na disku; datoteka na oddaljenem pogonu ali v arhivu se ureja kot prej.

## Projekti

![Projekt: drevo njegove mape na levi, dve datoteki v zavihkih in besedilo druge](shots/project.svg)

*Datoteka > Projekti > Odpri...* izbere mapo v [drevesu](trees.md#zamenjava-mape) in jo odpre kot projekt: okno
urejevalnika z datotekami mape v drevesu na levi in zavihkom za vsako odprto datoteko nad besedilom. Mapa je lahko na
disku ali kjer koli, kamor seže plošča, na primer na strežniku SFTP, v arhivu ali v vsebniku; datoteka z drugega
pogona se prenese in ob shranjevanju vrne, kot to naredi `F4` tam.

| Tipka ali miška | Kaj naredi |
|---|---|
| `Enter` ali dvojni klik na datoteki v drevesu | Odpre jo v zavihku ali prinese njen zavihek naprej |
| `Enter` na mapi, `+`, `-` | Odpre ali zapre vejo |
| `Alt+F1` | Premik med drevesom in besedilom |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Naslednji zavihek, prejšnji |
| Klik na zavihek | Pokaže njegovo datoteko |
| Klik na `×` zavihka | Zapre ga; če je bilo besedilo spremenjeno, najprej vpraša |
| Vlečenje zavihka | Premakne ga po traku |
| Desni klik na zavihek | *Zapri*, *Zapri vse*, *Zapri ostale* |
| Vlečenje črte med drevesom in besedilom | Razširi ali zoži drevo; dvojni klik ga povrne |
| `Ctrl+R`, `Ctrl+H` v drevesu | Znova prebere drevo; pokaže ali skrije datoteke s piko |

Vsak zavihek hrani svoj kazalec, blok, oznake in razveljavitev, `F2`, iskanje in meni *Urejevalnik* pa delujejo na
prikazanem zavihku. `Ctrl+F2` shrani vsak spremenjeni zavihek. Zaprtje okna vpraša po vsaki spremenjeni datoteki
zaporedoma.

*Datoteka > Projekti > Seznam...* našteje prej odprte projekte, najnovejši najprej, kot to naredi seznam prej
urejanih datotek (`Space` pripne enega, `Delete` ga pozabi). Projekt se znova odpre, kot ste ga pustili: njegovi
zavihki, prikazani zavihek, mesto v vsaki datoteki, širina drevesa in njegove odprte veje. Zadnjih pet odprtih
projektov je navedenih tudi na koncu samega menija *Projekti*, oštevilčenih od `1` do `5`.
