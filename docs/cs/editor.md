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
