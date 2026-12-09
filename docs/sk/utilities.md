# Nástroje

## Zoznam procesov

*Nástroje > Zoznam procesov* zobrazí bežiace procesy.

![Okno Zoznam procesov: osem procesov s ich používateľom, stavom, podielom CPU, pamäťou a príkazom](shots/process-list.svg)

| Kláves | Čo robí |
|---|---|
| Písanie, `F4` | Zúži zoznam na procesy, ktorých príkaz, názov, používateľ alebo číslo obsahuje text; `Esc` ho vymaže |
| `Ctrl+T` | Zobrazí procesy ako strom rodičov a potomkov |
| `Ctrl+H` | Zobrazí iba vaše vlastné procesy |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | Zoradí podľa čísla, používateľa, stavu, zaťaženia CPU, pamäte, príkazu |
| `Left`, `Right` | Posúva dlhé príkazy |
| `F3` | Zobrazí podrobnosti procesu |
| `F7` | Pošle signál podľa vášho výberu |
| `F8`, `Del` | Ukončí proces po opýtaní |
| `Ctrl+R` | Znova načíta zoznam |

Kliknutie na titulok stĺpca zoradí podľa neho. Keď je signál odmietnutý pre nedostatok oprávnení, ponúkne sa vám
poslať ho ako root.

## Služby

*Nástroje > Služby* zobrazí systémové služby a ovláda ich cez systemd, OpenRC, runit alebo SysVinit.

![Okno Služby: sedem jednotiek s ich stavom a tým, či sa spúšťajú pri štarte systému](shots/services.svg)

| Kláves | Čo robí |
|---|---|
| `Enter` | Zobrazí podrobnosti služby |
| `F3` | Zobrazí jej záznam a sleduje ho |
| `F4` | Upraví jej konfiguráciu |
| `F5`, `F6`, `F7` | Spustí, reštartuje, znova načíta |
| `F8`, `Del` | Zastaví po opýtaní |
| `Ctrl+E`, `Ctrl+D` | Povolí a zakáže spúšťanie pri štarte systému |
| `Ctrl+U` | Zobrazí vaše vlastné služby |
| `Ctrl+A` | Zobrazí jednotky každého typu |
| `Ctrl+S` | Filtruje zoznam |
| `Ctrl+R` | Znova načíta zoznam |

Zmena systémovej služby zvyčajne vyžaduje root, čo sa vám ponúkne.

## Monitor systému

*Nástroje > Monitor systému* zobrazí zaťaženie každého procesora, použitú pamäť a swap a teploty
a otáčky ventilátorov, ktoré počítač hlási.

![Okno Monitor systému: stĺpec pre každý procesor, pamäť a swap a dve teploty](shots/system-monitor.svg)

## Úprava prostredia

*Nástroje > Upraviť prostredie* zobrazí premenné prostredia, ktoré dostávajú programy spustené z Navigatora,
a umožní ich meniť.

![Editor premenných prostredia: premenné v zozname a hodnota premennej pod kurzorom](shots/environment.svg)

- *Premenné* uvádza názvy. Hodnota premennej pod kurzorom je na riadku *Hodnota*, kde ju môžete upraviť.
- *Premenovať* dá premennej iný názov.
- *Pridať* pridá novú premennú.
- *Odstrániť* odstráni premennú pod kurzorom.
- *OK* ponechá zmeny; *Zrušiť* ich všetky zahodí.

Zmeny sa odteraz prejavia v programoch, ktoré Navigator spúšťa: vonkajší prehliadač a editor, príkazy
používateľskej ponuky a shell v konzole. Trvajú, kým Navigator neopustíte.

## Informácie o systéme

*Nástroje > Informácie o systéme* ukáže, čo je počítač: *Základná doska* a procesor, *Diskové jednotky*,
*Pamäť* a pod *Ostatné* systém, jeho jadro, názov hostiteľa a ako dlho beží.

![Okno Informácie o systéme: základná doska, disky, pamäť a systém](shots/system-information.svg)

## Kalendár

*Nástroje > Kalendár* zobrazí mesiac s vyznačeným dneškom. Pod týždňami je deň pod kurzorom vypísaný
vo formáte dátumu z nastavení [Krajina](settings.md#krajina).

![Okno Kalendár s januárom 2026](shots/calendar.svg)

| Kláves | Čo robí |
|---|---|
| Šípky | Presúvajú z dňa na deň |
| `PgUp`, `PgDn` | Predchádzajúci a nasledujúci mesiac |
| `Ctrl+PgUp`, `Ctrl+PgDn` | Predchádzajúci a nasledujúci rok |
| `M`, `Y` | Vyberie mesiac alebo rok zo zoznamu |
| `T` | Prejde na dnešok; aj tlačidlo *Na dnešný dátum* |
| `C` | Prepne medzi iným kalendárom a gregoriánskym |
| `Esc` | Zavrie kalendár |

Ponuka *Kalendár* má rovnaké príkazy a dva ďalšie. *Kalendárny systém* zobrazí mesiac v inom kalendári,
napríklad hebrejskom, islamskom alebo perzskom. *Zobrazenie kalendára* určuje, čo sa z neho zobrazí vedľa gregoriánskeho
mesiaca: iba jeho mesiac, deň v ňom vypísaný pod gregoriánskym mesiacom, jeho mesiac s gregoriánskym dňom
vypísaným pod ním, alebo oba mesiace vedľa seba.

## Tabuľka znakov

`Ctrl+B` alebo *Nástroje > Tabuľka znakov* nájde znak a napíše ho tam, kde je kurzor.

![Okno Tabuľka znakov: bloky vľavo, znaky bloku Basic Latin a názov a kódy vybraného znaku](shots/character-table.svg)

- *Hľadať* nájde znaky podľa názvu, napríklad `arrow` alebo `euro`.
- Zoznam vľavo vyberá skupinu znakov a riadok pod ním zužuje skupiny podľa názvu.
- Mriežka vpravo zobrazuje skupinu. Znak pod kurzorom je opísaný dole.
- *Vložiť* napíše znak a *Kópia* ho dá do schránky.

Na termináli nastavenom na obyčajné znaky ASCII je tabuľkou *Tabuľka ASCII* z DOS Navigatora: 256 znakov
s kódom znaku pod kurzorom desiatkovo a hexadecimálne.

## SmartPad

`Alt+Q` alebo *SmartPad* v ponuke `≡` otvorí poznámkový blok, ktorý sa uchováva z jednej relácie do druhej. Pri každom
otvorení pridá na koniec riadok s dátumom a časom a umiestni pod neho kurzor, takže blok sa číta ako denník.
Je to okno [editora](editor.md) a pri zatvorení sa uloží samo.

## Systémová ponuka

Ponuka `≡` na ľavom konci lišty ponúk má to, čo patrí Navigatoru ako celku.

| Položka | Čo robí |
|---|---|
| *O programe* | Zobrazí verziu, licenciu a autora |
| *Paleta príkazov* | Nájde ľubovoľný [príkaz](windows.md#paleta-príkazov) podľa niekoľkých jeho písmen |
| *Obnoviť obrazovku* | Namaľuje celú obrazovku znova, cez to, čo na nej zanechal iný program |
| *Oddych obrazovky* | Spustí šetrič obrazovky hneď |
| *Zachytenie obrazovky*, `Shift+Alt+Ins` | Skopíruje obdĺžnik obrazovky do schránky |
| *Výstup konzoly*, `Alt+F5` | Zobrazí [konzolu](console.md#konzola), kým nestlačíte kláves |
| *Okno výstupu*, `Ctrl+O` | Odloží okná, aby ste mohli písať v konzole, a vráti ich |
| *SmartPad*, `Alt+Q` | Otvorí [poznámkový blok](#smartpad) |
| *Kôš zap./vyp.* | Zobrazí alebo skryje kôš, na ktorý sa púšťajú súbory na odstránenie |
| *Hry > Tetris a Pentix*, `Alt+F9` | Otvorí [hru](game.md) |

`Alt+X` opustí Navigator. Najprv sa opýta; *Už sa nepýtať* v otázke alebo *Potvrdenie ukončenia* na stránke
[Potvrdenia](settings.md#potvrdenia) nastavení otázku vypne.
