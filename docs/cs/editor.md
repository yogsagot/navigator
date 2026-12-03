# Editor

`F4` otevře soubor pod kurzorem v editoru. Každý příkaz je také v nabídce *Editor*, která je na liště nabídek, dokud
je editor otevřený.

![Editor se souborem v Pythonu: text je barevný a na spodním rámu je řádek, sloupec, konec řádku a kódování](shots/editor.svg)

## Klávesy

| Klávesa | Co dělá |
|---|---|
| `F2` | Uloží |
| `Shift+F2` | Uloží pod jiným jménem |
| `Ctrl+F4` | Zavře editor; byl-li text změněn, nejprve se zeptá |
| `Alt+Backspace` | Zpět |
| `Alt+Shift+Backspace` | Znovu |
| `Ctrl+Y` | Smaže řádek |
| `Ctrl+Backspace` | Smaže slovo vlevo |
| `Ctrl+N` | Vloží řádek |
| `F7`, `Ctrl+F7` | [Hledání a nahrazování](#hledání-a-nahrazování) |
| `Alt+G` | [Přechod na řádek](#přechod-na-řádek) |
| `Alt+PgUp` | Seznam dříve upravovaných souborů |

## Otevření souboru

| Klávesa nebo položka | Co otevře |
|---|---|
| `F4` | Soubor pod kurzorem |
| `Alt+F4`, `Ctrl+K`, *Soubor > Editovat > Alternativní editor* | Soubor pod kurzorem v druhém editoru: viz níže |
| `Shift+F4`, *Soubor > Editovat > Nový soubor* | Soubor, který zadáte v [dialogovém okně souboru](dialogs.md#výběr-souboru). Jméno, které ještě neexistuje, se vytvoří při uložení |
| *Soubor > Editovat > Otevřít* | Soubor, který vyberete v dialogovém okně souboru, bez potřeby správce souborů. Jméno, které ještě neexistuje, se vytvoří při uložení |
| `Alt+PgUp` | Soubor ze seznamu dříve upravovaných souborů |

`F4` používá editor Navigatoru a *Alternativní editor* jiný program: ten, který pro soubor uvádí `editors.ini`
([asociace souborů](user-menu.md#asociace-souborů)), jinak seznam editorů nainstalovaných pro terminál, například
`vim` nebo `nano`, přičemž vybraný běží ve vlastním okně. Když je na stránce [Systém](settings.md#systém) nastavení
zrušeno zaškrtnutí volby *Interní editor*, obě klávesy si role vymění: `F4` spustí program z `editors.ini`, jinak
`$EDITOR`, a *Alternativní editor* použije editor Navigatoru. `Ctrl+K` je k dispozici proto, že mnoho správců oken
na `Alt+F4` zavře terminál.

`F4` na adresáři otevře jeho [atributy souboru](file-operations.md#atributy-souborů).

Soubor, který byl upravován dříve, se otevře tam, kde jste skončili.

## Bloky a schránka

Blok označíte tak, že při pohybu kurzoru držíte `Shift`, nebo tažením myší.

| Klávesa | Co dělá |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Zkopíruje blok |
| `Shift+Del`, `Ctrl+X` | Vyjme blok |
| `Shift+Ins`, `Ctrl+V` | Vloží |
| `Ctrl+Del` | Smaže blok |
| `Alt+Shift+I`, `Alt+Shift+O` | Odsadí blok a zruší jeho odsazení |
| `Alt+Shift+U`, `Alt+Shift+L` | Převede blok na velká, na malá písmena |
| `Alt+T` | Seřadí řádky bloku |
| `Alt+H` | Skryje nebo zobrazí blok |

[Kopírování a vkládání](clipboard.md) vysvětluje, které klávesy pro kopírování a vkládání fungují ve kterém
terminálu.

Podnabídka *Nastavení* přepíná chování tohoto okna, například automatické odsazování, čísla řádků a zvýraznění
syntaxe. S čím nový editor začíná, se nastavuje na stránce [Editor/prohlížeč](settings.md#editorprohlížeč) nastavení.

## Hledání a nahrazování

`F7` hledá text a `Ctrl+F7` jej nahrazuje. `Shift+F7` zopakuje poslední hledání, včetně nahrazení.

Dialogové okno se otevře s odhadem toho, co hledáte: s označeným textem, je-li na jednom řádku, jinak se slovem pod
kurzorem.

![Dialogové okno Nahradit v editoru: hledaný text, nový text, volby, směr, rozsah a počátek](shots/editor-replace.svg)

- *Hledaný text* je text, který se má hledat. `Down` na tomto řádku otevře historii dřívějších hledání.
- *Nový text* je při nahrazování to, co se vloží na jeho místo.

### Volby

- *Rozlišovat velikost* rozlišuje velká a malá písmena.
- *Pouze celá slova* přeskočí shodu, která je součástí delšího slova.
- *Potvrzovat nahrazení* se před každým nahrazením zeptá: *Ano*, *Ne*, *Vše* pro toto a všechna další, nebo
  *Storno*.

### Kde hledat

- *Směr*: *Vpřed* ke konci textu, nebo *Vzad* k jeho začátku.
- *Rozsah*: *Celý text* prohledá celý text, *Vybraný text* jen označený blok.
- *Počátek*: *Celá oblast* začne na začátku rozsahu, *Od kurzoru* u kurzoru.

### Nahrazování

*OK* nahradí první shodu. *Nahradit vše* nahradí všechny a oznámí, kolik jich bylo nahrazeno. Každé nahrazení lze
vrátit samostatně.

### Lišta hledání

`Ctrl+F` a `Ctrl+R` otevřou místo dialogového okna lištu uvnitř okna editoru. Hledá už během psaní, zvýrazní všechny
shody na obrazovce a umí hledat podle regulárního výrazu.

## Přechod na řádek

![Dialogové okno Přejít na řádek s číslem 120, naposledy zadaným, v řádku](shots/go-to-line.svg)

`Alt+G` se zeptá na číslo řádku a umístí kurzor na tento řádek. Řádky se počítají od 1. Dialogové okno se otevře
s číslem, které jste zadali naposledy.

## Okraje

![Dialogové okno Okraje: levý okraj 0, pravý okraj 72 a odsazení odstavce 4](shots/margins.svg)

*Editor > Odstavec > Okraje* nastavuje tři čísla, mezi kterými pracuje formátování odstavců. Platí jen pro toto okno
editoru; počáteční hodnoty pocházejí z nastavení editoru.

- *Levý okraj* je sloupec, na kterém začíná každý řádek.
- *Pravý okraj* je poslední sloupec, kam smí řádek sahat.
- *Odstavec* je sloupec, na kterém začíná první řádek odstavce.

Chcete-li odstavec naformátovat, označte jej jako blok a stiskněte `Alt+J` pro zarovnání do bloku, `Alt+L` pro
zarovnání k levému okraji, `Alt+R` k pravému, nebo `Alt+C` pro vystředění. Celý blok se považuje za jeden odstavec.

## Zvýraznění syntaxe

Editor a prohlížeč barví text programu, webové stránky, konfiguračního souboru a mnoha dalších podle toho, čím
která část je. Jaké obarvení soubor dostane, rozhoduje jeho jméno v `highlight.ini`, a u skriptu bez známé přípony
jeho první řádek, například `#!/bin/sh`: *Volby > Soubor zvýraznění* tento soubor otevře v editoru.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Každý oddíl je [maska souborů](panels.md#masky-souborů). Jazyk vybere první oddíl, který souboru odpovídá a uvádí
  `lexer`; soubor, který si žádný oddíl nevezme, ponechá na odhadu Pygments.
- `lexer` jmenuje jazyk tak, jak jej jmenuje Pygments (vypíše je `python3 -m pygments -L lexers`). `none` nebarví
  nic; `auto` nechá Pygments odhadnout jazyk podle jména a obsahu.
- Oddíl může pro tyto soubory také nastavit volby editoru, pod jmény, která mají v oddílu `[editor]` souboru
  `navigator.ini`: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`, `right_margin`,
  `line_ending` a další. Každá se vezme z prvního odpovídajícího oddílu, který ji nastavuje. Komentáře v samotném
  souboru je vypisují všechny. Soubor upravovaný dříve si ponechá volby, se kterými byl opuštěn.

Pro jedno okno vybere *Editor > Typ souboru* (`Ctrl+Shift+H`) jiný jazyk a *Editor > Nastavení > Zvýraznění
syntaxe* obarvení vypíná a zapíná. Barvy jsou dány motivem.

## Rozdělený náhled

*Editor > Nastavení > Rozdělený náhled* (`Ctrl+Shift+P`, nebo `‖` na spodním rámu) zobrazí soubor Markdown nebo HTML
vykreslený vpravo od jeho textu, tak jak jej zobrazuje [značkovací pohled](viewer.md#co-zobrazuje-zvláštním-způsobem)
klávesy `F3`, a průběžně jej aktualizuje podle toho, co píšete. Vykreslená strana sleduje text: její horní okraj je
ta část, ve které leží první řádek textu na obrazovce. Přetažením čáry mezi oběma stranami jednu z nich rozšíříte;
poklepání je opět rozdělí rovnoměrně. U jiných souborů je položka zašedlá. Soubor se znovu otevře s rozdělením
tak, jak jste je opustili.

![Editor se souborem Markdown: text vlevo, tytéž poznámky vykreslené vpravo](shots/editor-preview.svg)

## Jazykové servery

Jazykový server je program, který rozumí jednomu jazyku -- Pythonu, C, Rustu, Go, TypeScriptu a dalším -- a říká,
co je v textu špatně, zatímco se píše. Se zapnutou volbou *Editor > Nastavení > Jazykový server* editor otevře text
na serveru pro jeho druh souboru, posílá mu, co píšete, a podtrhává, co server hlásí. Se zapnutou volbou *Čísla
řádků* ukazuje značka vedle čísla stav řádku: chybu, varování nebo poznámku.

Server zná také jména v textu: kde je každé definováno, kde je použito a co je zač.

| Klávesa | Co dělá |
|---|---|
| `Alt+Down` | Přejde na další problém, za posledním na první; jeho zpráva se mimochodem zobrazí |
| `Alt+Up` | Přejde na předchozí |
| `F12` | Přejde tam, kde je definováno jméno pod kurzorem, a otevře jeho soubor, je-li jiný -- v projektu v kartě okna projektu; více míst nabídne v dialogovém okně |
| `Shift+F12` | Všechna místa, kde je jméno pod kurzorem použito, v dialogovém okně; vyberte jedno a přejdete na ně |
| `Ctrl+Alt+Left` | Vrátí se tam, odkud byl proveden poslední `F12` nebo odkaz; znovu pro ten předchozí |
| `Ctrl+Shift+I` | Co server říká o jméně pod kurzorem -- jeho typ, jeho dokumentaci -- vedle něj, až do další klávesy |
| `Ctrl+Space` | Jména, která mohou stát na místě kurzoru, v dialogovém okně pod ním; psaní seznam zužuje, `Enter` vloží vybrané místo započatého jména. Jediné se vloží hned |
| `Ctrl+Shift+Space` | Volání, ve kterém je kurzor: jeho parametry, právě psaný zvýrazněný |
| `Ctrl+Alt+L` | Rozvrhne text tak, jak to dělá server: odsazení, mezery, zalomení řádků. S označeným blokem jen jeho řádky, pokud to server umí |
| `Shift+F6` | Přejmenuje jméno pod kurzorem: zeptá se na nové jméno a pak je změní všude, kde je použito |
| `Alt+Enter` | Co server nabízí zde udělat -- opravit problém pod kurzorem, uklidit importy -- v dialogovém okně; vyberte jednu možnost a provede se |

Co tyto příkazy mění, se mění v editoru, nikdy přímo na disku: soubor, kterého se změna týká a který není otevřený,
se otevře ve vlastním okně, s textem změněným a neuloženým, takže si jej můžete prohlédnout a uložit -- nebo změnu
tam vrátit, jeden krok pro každý soubor. Doplnění, které potřebuje import, jej přinese také, v tomtéž kroku zpět.

Něco z toho přichází samo během psaní: po `.` se otevře dialogové okno se jmény a po `(` se vedle kurzoru zobrazí
parametry volání, které vás při psaní čárek provázejí od jednoho k dalšímu -- které znaky to dělají, je volbou
serveru.

Všechny jsou v nabídce *Editor > Jazykový server* a po kliknutí pravým tlačítkem do textu v nabídce *Nástroje
jazykového serveru*, spolu s položkou *Problémy* (`Ctrl+Alt+P`), která vypíše všechny problémy v dialogovém okně,
ze kterého jeden vyberete. Zprávu ukáže také podržení myši nad podtrženým slovem. `Ctrl+Shift+I`
a `Ctrl+Shift+Space` se k Navigatoru dostanou jen v terminálu, který umí protokol klávesnice kitty; jinde použijte
nabídku.

Pro nový editor je volba vypnutá; *Jazykový server* ve *Volby > Konfigurace > Editor/prohlížeč* ji zapne pro
všechny. Který server běží pro který soubor, určuje `lsp.ini` vedle `navigator.ini`, který otevře *Volby > Soubor
jazykových serverů*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Každý oddíl je [maska souborů](panels.md#masky-souborů); server vybere první, která souboru odpovídá.
- `command` je příkazový řádek serveru. Prázdný, nebo `none`, znamená pro tyto soubory žádný server.
- `language` je jméno jazyka tak, jak jej znají servery.
- `roots` uvádí soubory nebo složky, které označují nejvyšší složku projektu; hledají se od složky souboru nahoru.
  Server se spustí jednou pro každý projekt, sdílejí jej všechny soubory v něm a zastaví se minutu po zavření
  posledního z nich.

Soubor uvádí obvyklé servery: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` a `jdtls`. Nejsou součástí Navigatoru: nainstalujte ty, které chcete.
Server, který není nainstalován, je ohlášen jednou, když si jej soubor poprvé vyžádá. Na serveru se otevírají jen
soubory na disku; soubor na vzdálené jednotce nebo v archivu se upravuje jako dřív.

## Projekty

![Projekt: strom jeho složky vlevo, dva soubory v kartách a text druhého z nich](shots/project.svg)

*Soubor > Projekty > Otevřít* vybere složku ze [stromu](trees.md#změna-adresáře) a otevře ji jako projekt: okno
editoru se soubory složky ve stromu vlevo a s kartou pro každý otevřený soubor nad textem. Složka může být na disku
nebo kdekoli, kam dosáhne panel, například na serveru SFTP, v archivu nebo v kontejneru; soubor z jiné jednotky se
načte a při uložení vrátí zpět, jak to tam dělá `F4`.

| Klávesa nebo myš | Co dělá |
|---|---|
| `Enter` nebo poklepání na soubor ve stromu | Otevře jej v kartě, nebo přenese jeho kartu dopředu |
| `Enter` na adresáři, `+`, `-` | Rozbalí nebo sbalí větev |
| `Alt+F1` | Přechází mezi stromem a textem |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Další karta, předchozí karta |
| Kliknutí na kartu | Zobrazí její soubor |
| Kliknutí na `×` karty | Zavře ji; byl-li text změněn, nejprve se zeptá |
| Tažení karty | Přesune ji po liště |
| Kliknutí pravým tlačítkem na kartu | *Zavřít*, *Zavřít vše*, *Zavřít ostatní* |
| Tažení čáry mezi stromem a textem | Rozšíří nebo zúží strom; poklepání jej vrátí zpět |
| `Ctrl+R`, `Ctrl+H` ve stromu | Znovu načte strom; zobrazí nebo skryje soubory začínající tečkou |

Každá karta si uchovává vlastní kurzor, blok, značky a historii kroků zpět a `F2`, hledání a nabídka *Editor*
pracují se zobrazenou kartou. `Ctrl+F2` uloží všechny změněné karty. Zavření okna se postupně zeptá na každý změněný
soubor.

*Soubor > Projekty > Seznam* vypíše dříve otevřené projekty, nejnovější první, stejně jako seznam dříve upravovaných
souborů (`Space` jeden připne, `Delete` jej zapomene). Projekt se znovu otevře tak, jak jste jej opustili: jeho
karty, zobrazená karta, místo v každém souboru, šířka stromu a jeho otevřené větve. Posledních pět otevřených projektů
je také uvedeno na konci samotné nabídky *Projekty*, očíslovaných `1` až `5`.
