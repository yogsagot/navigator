# Jazykové servery

Jazykový server je program, ktorý rozumie jednému jazyku -- Pythonu, C, Rustu, Go, TypeScriptu a ďalším -- a hovorí,
čo je v texte zlé, kým sa píše. So zapnutým *Editor > Možnosti > Jazykový server* editor otvorí text na serveri
pre daný druh súboru, posiela mu to, čo píšete, a podčiarkuje to, čo server nahlási. So zapnutými *Číslami
riadkov* ukazuje značka vedľa čísla riadok: chybu, varovanie alebo poznámku.

Server pozná aj názvy v texte: kde je každý definovaný, kde sa používa a čo to je.

| Kláves | Čo robí |
|---|---|
| `Alt+Down` | Prejde na ďalší problém, dokola k prvému; jeho správa sa mimochodom zobrazí |
| `Alt+Up` | Prejde na predchádzajúci |
| `F12` | Prejde tam, kde je definovaný názov pri kurzore, a ak je v inom súbore, otvorí ho -- v projekte (zásuvný modul *projects*) na karte okna projektu; viac miest sa ponúkne v dialógovom okne |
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

Voľba je pre nový editor vypnutá; *Jazykový server* v *Možnosti > Nastavenia > Jazykový server* ju zapne pre
každý. Ktorý server beží pre ktorý súbor, určuje `lsp.ini` vedľa `navigator.ini`, ktorý otvára *Možnosti > Upraviť
súbor jazykových serverov*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Každá sekcia je [maska súborov](../panels.md#masky-súborov); prvá, ktorá súboru vyhovuje, vyberie server.
- `command` je príkazový riadok servera. Prázdny alebo `none` znamená, že pre tieto súbory nie je server.
- `language` je názov jazyka, ako ho poznajú servery.
- `roots` uvádza súbory alebo priečinky, ktoré označujú najvyšší priečinok projektu, hľadané od priečinka súboru
  smerom hore. Server sa spúšťa raz pre každý projekt, zdieľa ho každý súbor v ňom a zastaví sa minútu po zatvorení
  jeho posledného súboru.

Súbor uvádza obvyklé servery: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` a `jdtls`. Nie sú súčasťou Navigatora: nainštalujte si tie, ktoré
chcete. Nenainštalovaný server sa oznámi raz, keď o neho súbor prvýkrát požiada. Na serveri sa otvárajú len súbory
na disku; súbor na vzdialenej jednotke alebo v archíve sa upravuje ako predtým.
