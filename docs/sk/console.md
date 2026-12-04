# Príkazový riadok a konzola

Pod panelmi je príkazový riadok a za oknami konzola: terminál, v ktorom beží váš shell.

## Príkazový riadok

Všetko, čo píšete, kým má klávesnicu panel, ide do príkazového riadka. `Enter` ho spustí v shelli, v adresári
aktívneho panela, a výstup sa zobrazí v konzole.

![Príkazový riadok s napísaným „cat s“ a zoznamom dvoch názvov, ktoré ho dopĺňajú](shots/completion.svg)

| Kláves | Čo robí |
|---|---|
| `Enter` | Spustí príkaz |
| `Ctrl+Enter` | Vloží na riadok názov súboru pod kurzorom |
| `Ctrl+E`, `Ctrl+X` | Vyvolá predchádzajúci a nasledujúci príkaz |
| `Tab` | Dopĺňa písané slovo, keď je na riadku text |
| `Esc` | Vymaže riadok |

Kým je na riadku text, `Left`, `Right`, `Home` a `End` ho upravujú. `Enter` na programe v paneli ho spustí.

Po príkaze panely znova načítajú svoje adresáre a aktívny panel nasleduje shell, ak príkaz zmenil adresár.

## Konzola

`Ctrl+O` skryje okná a zobrazí konzolu; ďalšie `Ctrl+O` ich vráti. Kým sú okná skryté, klávesy idú shellu
alebo programu, ktorý v ňom beží.

![Konzola: dva príkazy napísané pri výzve shellu, ls -l a git status --short, s ich výstupom, a príkazový riadok dole](shots/console.svg)

`Shift+PgUp` a `Shift+PgDn` posúvajú späť v tom, čo konzola zobrazila, a `Shift+Up` a `Shift+Down`
posúvajú po riadku.

Kým v konzole beží program, dostáva každý kláves, vrátane `F1` a `F10`; program najprv ukončite jeho vlastným
spôsobom.

## Príkaz v okne

Príkaz môže bežať vo vlastnom okne vedľa panelov namiesto konzoly. Začnite príkazový riadok znakom `&`, alebo
stlačte `Shift+Enter` namiesto `Enter`.

![Vzdialený shell v okne s titulkom ssh backup@files.example.org: úvodné hlásenie servera a príkaz df s jeho výstupom](shots/command-window.svg)

Program v okne dostáva každý kláves okrem tých, ktoré prinášajú do popredia iné okno. Keď skončí, okno
si ponechá výstup a jeho titulok hovorí, ako program skončil; `Esc` alebo `Enter` ho zavrie. Zatvorením okna
počas behu programu sa program ukončí.

*Nástroje > Vzdialený shell* otvorí v takom okne shell na serveri, v kontajneri alebo na zariadení.

## Spustenie príkazu

*Súbor > Spustiť príkaz OS* sa opýta na príkaz na riadku, ktorý zdieľa históriu s príkazovým riadkom.

- *V okne* ho spustí vo vlastnom okne, nie v konzole.
- *Zväčšené* otvorí toto okno cez celú pracovnú plochu.
- *Modálne* drží klávesnicu v tomto okne, kým sa nezavrie.

## História príkazov

`Alt+F8` alebo *Nástroje > História príkazov* zobrazí zoznam príkazov, ktoré ste napísali, najnovší posledný.

![Okno História príkazov: šesť príkazov, prvý označený ako ponechaný, a tlačidlá Spustiť, Vložiť, Upraviť, Odstrániť a Zrušiť](shots/command-history.svg)

- *Spustiť* alebo `Enter` spustí príkaz pod kurzorom.
- *Vložiť* ho vloží na príkazový riadok bez spustenia.
- *Upraviť* ho zmení v okne; zmenený príkaz sa stane najnovším.
- *Odstrániť* alebo `Del` ho odstráni z histórie.

Písanie v zozname ide do riadka *Filter* nad ním a zoznam zobrazí iba príkazy, ktoré obsahujú text, bez ohľadu na veľkosť písmen; `Esc` ho vymaže a robí to aj *X* vedľa neho.

*Nástroje > Neostré hľadanie v histórii*, `Alt+Shift+F8`, hľadá pomocou `fzf` v príkazoch napísaných tu aj v shelli.

## História súborov

`Alt+PgDn` zobrazí zoznam predtým prezeraných súborov a `Alt+PgUp` predtým upravovaných; v ponuke *Nástroje* sú to
*História zobrazení súborov* a *História úprav súborov*. *Otvoriť* znova otvorí súbor pod kurzorom a *Odstrániť záznam*
ho odstráni zo zoznamu.
