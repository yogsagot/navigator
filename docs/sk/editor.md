# Editor

`F4` otvorí súbor pod kurzorom v editore. Každý príkaz je aj v ponuke *Editor*, ktorá je na lište ponúk, kým je
editor otvorený.

![Editor so súborom Pythonu: text je zafarbený a na spodnom ráme je riadok, stĺpec, koniec riadka a kódovanie](shots/editor.svg)

## Klávesy

| Kláves | Čo robí |
|---|---|
| `F2` | Uloží |
| `Shift+F2` | Uloží pod iným názvom |
| `Ctrl+F4` | Zatvorí editor; ak sa text zmenil, najprv sa opýta |
| `Alt+Backspace` | Späť |
| `Alt+Shift+Backspace` | Znova |
| `Ctrl+Y` | Odstráni riadok |
| `Ctrl+Backspace` | Odstráni slovo vľavo |
| `Ctrl+N` | Vloží riadok |
| `F7`, `Ctrl+F7` | [Hľadanie a nahradenie](#hľadanie-a-nahradenie) |
| `Alt+G` | [Prejsť na riadok](#prejsť-na-riadok) |
| `Alt+PgUp` | Zobrazí zoznam predtým upravovaných súborov |

## Otvorenie súboru

| Kláves alebo položka | Čo otvorí |
|---|---|
| `F4` | Súbor pod kurzorom |
| `Alt+F4`, `Ctrl+K`, *Súbor > Upraviť > Iný editor* | Súbor pod kurzorom v druhom editore: pozrite nižšie |
| `Shift+F4`, *Súbor > Upraviť > Upraviť nový súbor* | Súbor, ktorý pomenujete v [dialógu súborov](dialogs.md#výber-súboru). Názov, ktorý ešte neexistuje, sa vytvorí pri uložení |
| *Súbor > Upraviť > Otvoriť* | Súbor, ktorý vyberiete v dialógu súborov, bez potreby správcu súborov. Názov, ktorý ešte neexistuje, sa vytvorí pri uložení |
| `Alt+PgUp` | Súbor zo zoznamu predtým upravovaných súborov |

`F4` používa editor Navigatora a *Iný editor* iný program: ten, ktorý pre súbor určuje `editors.ini`
([asociácie súborov](user-menu.md#asociácie-súborov)), inak zoznam editorov nainštalovaných v termináli, ako
`vim` alebo `nano`, pričom vybraný beží vo vlastnom okne. Keď je na stránke [Systém](settings.md#systém)
nastavení voľba *Vnútorný editor* nezačiarknutá, tieto dva klávesy si vymenia úlohy: `F4` spustí program z
`editors.ini`, inak `$EDITOR`, a *Iný editor* použije editor Navigatora. `Ctrl+K` tu je preto, že mnohé správcovia
okien zatvárajú terminál na `Alt+F4`.

`F4` na adresári otvorí jeho [atribúty súboru](file-operations.md#atribúty-súborov).

Súbor, ktorý sa už predtým upravoval, sa otvorí tam, kde ste skončili.

## Bloky a schránka

Blok označíte tak, že pri pohybe kurzora držíte `Shift`, alebo ťaháte myšou.

| Kláves | Čo robí |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Skopíruje blok |
| `Shift+Del`, `Ctrl+X` | Vystrihne blok |
| `Shift+Ins`, `Ctrl+V` | Vloží |
| `Ctrl+Del` | Odstráni blok |
| `Alt+Shift+I`, `Alt+Shift+O` | Odsadí a zruší odsadenie bloku |
| `Alt+Shift+U`, `Alt+Shift+L` | Zmení blok na veľké písmená, na malé písmená |
| `Alt+T` | Zoradí riadky bloku |
| `Alt+H` | Skryje alebo zobrazí blok |

[Kopírovanie a vkladanie](clipboard.md) vysvetľuje, ktoré klávesy na kopírovanie a vkladanie fungujú v ktorom
termináli.

Podponuka *Možnosti* prepína správanie tohto okna, napríklad automatické odsadzovanie, čísla riadkov a zvýraznenie
syntaxe. S čím sa nový editor spúšťa, sa nastavuje na stránke [Editor/prehliadač](settings.md#editorprehliadač)
nastavení.

## Hľadanie a nahradenie

`F7` hľadá text a `Ctrl+F7` ho nahrádza. `Shift+F7` zopakuje posledné hľadanie vrátane nahradenia.

Dialógové okno sa otvorí s odhadom toho, čo hľadáte: označený text, ak je na jednom riadku, inak slovo pod
kurzorom.

![Dialógové okno Nahradiť v editore: hľadaný text, nový text, voľby, smer, rozsah a začiatok](shots/editor-replace.svg)

- *Hľadaný text* je text, ktorý sa hľadá. `Down` na riadku otvorí históriu predchádzajúcich hľadaní.
- *Nový text* je pri nahrádzaní to, čo sa dá na jeho miesto.

### Voľby

- *Rozlišovať veľkosť* odlišuje veľké písmená od malých.
- *Iba celé slová* preskočí zhodu, ktorá je súčasťou dlhšieho slova.
- *Pýtať sa pri nahradení* sa opýta pred každým nahradením: *Áno*, *Nie*, *Všetko* pre toto a každé ďalšie, alebo
  *Zrušiť*.

### Kde hľadať

- *Smer*: *Dopredu* smerom ku koncu textu, alebo *Dozadu* smerom k jeho začiatku.
- *Rozsah*: *Globálne* hľadá v celom texte, *Vybraný text* iba v označenom bloku.
- *Začiatok*: *Celý rozsah* začína na začiatku rozsahu, *Od kurzora* pri kurzore.

### Nahrádzanie

*OK* nahradí prvú zhodu. *Nahradiť všetko* nahradí každú a oznámi, koľko sa ich nahradilo. Každé nahradenie
možno vrátiť späť samostatne.

### Lišta hľadania

`Ctrl+F` a `Ctrl+R` otvoria namiesto dialógového okna lištu vnútri okna editora. Hľadá počas písania, zvýrazní
každú zhodu na obrazovke a vie hľadať podľa regulárneho výrazu.

## Prejsť na riadok

![Dialógové okno Prejsť na riadok s číslom 120, ktoré sa naposledy napísalo, vo vstupnom riadku](shots/go-to-line.svg)

`Alt+G` sa opýta na číslo riadka a nastaví kurzor na tento riadok. Riadky sa počítajú od 1. Dialógové okno sa
otvorí s číslom, ktoré ste napísali naposledy.

## Okraje

![Dialógové okno Okraje: ľavý okraj 0, pravý okraj 72 a odsadenie odseku 4](shots/margins.svg)

*Editor > Odsek > Okraje* nastavuje tri čísla, medzi ktorými formátovanie odsekov pracuje. Platia len pre toto okno
editora; východiskové hodnoty pochádzajú z nastavenia editora.

- *Ľavý okraj* je stĺpec, od ktorého každý riadok začína.
- *Pravý okraj* je posledný stĺpec, ktorého môže riadok dosiahnuť.
- *Odsek* je stĺpec, od ktorého začína prvý riadok odseku.

Odsek naformátujete tak, že ho označíte ako blok a stlačíte `Alt+J` na zarovnanie do bloku, `Alt+L` na zarovnanie
k ľavému okraju, `Alt+R` k pravému, alebo `Alt+C` na vycentrovanie. Celý blok sa považuje za jeden odsek.

## Zvýraznenie syntaxe

Editor a prehliadač farebne odlišujú text programu, webovej stránky, konfiguračného súboru a mnohých ďalších podľa
toho, čím je každá jeho časť. Ktoré zafarbenie súbor dostane, rozhoduje jeho názov v `highlight.ini` a pri skripte
bez známej prípony jeho prvý riadok, napríklad `#!/bin/sh`: *Možnosti > Upraviť súbor zvýraznenia* otvorí tento
súbor v editore.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Každá sekcia je [maska súborov](panels.md#masky-súborov). Prvá sekcia, ktorá súboru vyhovuje a určuje `lexer`,
  vyberie jazyk; súbor, ktorý nevyhovuje žiadnej sekcii, sa necháva na odhad Pygments.
- `lexer` určuje jazyk tak, ako ho pomenúva Pygments (`python3 -m pygments -L lexers` ich vypíše). `none` nezafarbí
  nič; `auto` nechá Pygments odhadnúť jazyk z názvu a obsahu.
- Sekcia môže pre tieto súbory nastaviť aj voľby editora pod názvami, ktoré majú v sekcii `[editor]` súboru
  `navigator.ini`: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`, `right_margin`,
  `line_ending` a ďalšie. Každá pochádza z prvej vyhovujúcej sekcie, ktorá ju nastavuje. Komentáre samotného súboru
  ich uvádzajú všetky. Súbor, ktorý sa upravoval predtým, si ponecháva voľby, s ktorými bol opustený.

Pre jedno okno vyberie iný jazyk *Editor > Typ súboru* (`Ctrl+Shift+H`) a *Editor > Možnosti > Zvýraznenie syntaxe*
zafarbenie vypne a zapne. Farby určuje motív.

## Náhľad vedľa

*Editor > Možnosti > Náhľad vedľa* (`Ctrl+Shift+P`, alebo `‖` na spodnom ráme) zobrazí súbor Markdown alebo HTML
vykreslený vpravo od jeho textu, tak ako ho ukazuje [zobrazenie značiek](viewer.md#čo-zobrazuje-osobitne) v `F3`,
a drží ho aktuálny podľa toho, čo píšete. Vykreslená strana sleduje text: jej začiatok je časť, v ktorej je prvý
riadok textu na obrazovke. Ťahaním čiary medzi nimi zväčšíte alebo zmenšíte ktorúkoľvek stranu; dvojité kliknutie
ich opäť rozdelí rovnomerne. Pri iných súboroch je položka sivá. Súbor sa znova otvorí s rozdelením, aké ste ho
opustili.

![Editor so súborom Markdown: vľavo text, vpravo tie isté poznámky vykreslené](shots/editor-preview.svg)

## Jazykové servery

Jazykový server je program, ktorý rozumie jednému jazyku -- Pythonu, C, Rustu, Go, TypeScriptu a ďalším -- a hovorí,
čo je v texte zlé, kým sa píše. So zapnutým *Editor > Možnosti > Jazykový server* editor otvorí text na serveri
pre daný druh súboru, posiela mu to, čo píšete, a podčiarkuje to, čo server nahlási. So zapnutými *Číslami
riadkov* ukazuje značka vedľa čísla riadok: chybu, varovanie alebo poznámku.

Server pozná aj názvy v texte: kde je každý definovaný, kde sa používa a čo to je.

| Kláves | Čo robí |
|---|---|
| `Alt+Down` | Prejde na ďalší problém, dokola k prvému; jeho správa sa mimochodom zobrazí |
| `Alt+Up` | Prejde na predchádzajúci |
| `F12` | Prejde tam, kde je definovaný názov pri kurzore, a ak je v inom súbore, otvorí ho -- v projekte na karte okna projektu; viac miest sa ponúkne v dialógovom okne |
| `Shift+F12` | Každé miesto, kde sa názov pri kurzore používa, v dialógovom okne; vyberte jedno a prejdite naň |
| `Ctrl+Alt+Left` | Vráti sa tam, odkiaľ sa naposledy použilo `F12` alebo odkaz; opakovaním k tomu predtým |
| `Ctrl+Shift+I` | Čo hovorí server o názve pri kurzore -- jeho typ, dokumentáciu -- vedľa neho, až do ďalšieho klávesu |
| `Ctrl+Space` | Názvy, ktoré možno dať na miesto kurzora, v dialógovom okne pod ním; písaním sa zoznam zužuje, `Enter` vloží vybraný na miesto začatého názvu. Jediný sa vloží hneď |
| `Ctrl+Shift+Space` | Volanie, v ktorom je kurzor: jeho parametre, písaný parameter zvýraznený |
| `Ctrl+Alt+L` | Rozloží text tak, ako to robí server: odsadenia, prázdne miesta, zalomenia riadkov. S označeným blokom iba jeho riadky, ak to server vie |
| `Shift+F6` | Premenuje názov pri kurzore: opýta sa na nový názov a potom ho zmení všade, kde sa používa |
| `Alt+Enter` | Čo server ponúka urobiť tu -- opraviť problém pod kurzorom, upratať importy -- v dialógovom okne; vyberte jedno a vykonajte ho |

Čo tieto príkazy menia, mení sa v editore, nikdy priamo na disku: súbor, ktorého sa zmena týka a ktorý nie je
otvorený, sa otvorí vo vlastnom okne so zmeneným a neuloženým textom, aby ste si ho mohli pozrieť a uložiť -- alebo
tam zmenu vrátiť späť, jedným krokom pre každý súbor. Doplnenie, ktoré potrebuje import, ho prinesie tiež, v tom
istom kroku späť.

Niečo prichádza samo počas písania: po `.` sa otvorí dialógové okno s názvami a po `(` sa parametre volania zobrazia
vedľa kurzora a sledujú vás od jedného k ďalšiemu, ako píšete čiarky -- ktoré znaky to spúšťajú, je voľbou servera.

Všetky sú v *Editor > Jazykový server* a po kliknutí pravým tlačidlom do textu v *Nástroje jazykového servera*,
spolu s *Problémy...* (`Ctrl+Alt+P`), ktoré vypíše každý problém v dialógovom okne, z ktorého si jeden vyberiete. Zobrazí správu aj
podržanie myši nad podčiarknutým slovom. `Ctrl+Shift+I` a `Ctrl+Shift+Space` dorazia k Navigatoru len v termináli,
ktorý ovláda protokol kitty pre klávesnicu; inde použite ponuku.

Voľba je pre nový editor vypnutá; *Jazykový server* v *Možnosti > Konfigurácia > Editor/prehliadač* ju zapne pre
každý. Ktorý server beží pre ktorý súbor, určuje `lsp.ini` vedľa `navigator.ini`, ktorý otvára *Možnosti > Upraviť
súbor jazykových serverov*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Každá sekcia je [maska súborov](panels.md#masky-súborov); prvá, ktorá súboru vyhovuje, vyberie server.
- `command` je príkazový riadok servera. Prázdny alebo `none` znamená, že pre tieto súbory nie je server.
- `language` je názov jazyka, ako ho poznajú servery.
- `roots` uvádza súbory alebo priečinky, ktoré označujú najvyšší priečinok projektu, hľadané od priečinka súboru
  smerom hore. Server sa spúšťa raz pre každý projekt, zdieľa ho každý súbor v ňom a zastaví sa minútu po zatvorení
  jeho posledného súboru.

Súbor uvádza obvyklé servery: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` a `jdtls`. Nie sú súčasťou Navigatora: nainštalujte si tie, ktoré
chcete. Nenainštalovaný server sa oznámi raz, keď o neho súbor prvýkrát požiada. Na serveri sa otvárajú len súbory
na disku; súbor na vzdialenej jednotke alebo v archíve sa upravuje ako predtým.

## Projekty

![Projekt: strom jeho priečinka vľavo, dva súbory na kartách a text toho druhého](shots/project.svg)

*Súbor > Projekty > Otvoriť* vyberie priečinok zo [stromu](trees.md#zmena-adresára) a otvorí ho ako projekt:
okno editora so súbormi priečinka v strome vľavo a kartou pre každý otvorený súbor nad textom. Priečinok môže byť
na disku alebo kdekoľvek, kam panel dosiahne, napríklad na serveri SFTP, v archíve alebo v kontajneri; súbor z inej
jednotky sa načíta a pri uložení vráti, ako to robí `F4` tam.

| Kláves alebo myš | Čo robí |
|---|---|
| `Enter` alebo dvojité kliknutie na súbor v strome | Otvorí ho na karte, alebo jeho kartu presunie dopredu |
| `Enter` na adresári, `+`, `-` | Otvorí alebo zatvorí vetvu |
| `Alt+F1` | Prepína medzi stromom a textom |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Nasledujúca karta, predchádzajúca |
| Kliknutie na kartu | Zobrazí jej súbor |
| Kliknutie na `×` karty | Zatvorí ju; ak sa text zmenil, najprv sa opýta |
| Ťahanie karty | Presunie ju po lište |
| Kliknutie pravým tlačidlom na kartu | *Zavrieť*, *Zavrieť všetko*, *Zavrieť ostatné* |
| Ťahanie čiary medzi stromom a textom | Zväčší alebo zmenší strom; dvojité kliknutie ho vráti |
| `Ctrl+R`, `Ctrl+H` v strome | Znova načíta strom; zobrazí alebo skryje súbory s bodkou |

Každá karta si ponecháva vlastný kurzor, blok, značky a históriu úprav a `F2`, hľadanie a ponuka *Editor* pôsobia
na zobrazenú kartu. `Ctrl+F2` uloží každú zmenenú kartu. Zatvorenie okna sa postupne pýta na každý zmenený súbor.

*Súbor > Projekty > Zoznam* vypíše predtým otvorené projekty, najnovšie prvé, ako to robí zoznam predtým
upravovaných súborov (`Space` jeden pripne, `Delete` ho zabudne). Projekt sa znova otvorí tak, ako ste ho
nechali: jeho karty, zobrazená karta, miesto každého súboru, šírka stromu a jeho otvorené vetvy. Posledných päť
otvorených projektov je uvedených aj na konci samotnej ponuky *Projekty*, číslovaných `1` až `5`.
