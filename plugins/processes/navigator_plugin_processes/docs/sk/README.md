# Zoznam procesov

*Nástroje > Zásuvné moduly > Zoznam procesov* zobrazí bežiace procesy.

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

## Monitor systému

*Nástroje > Zásuvné moduly > Monitor systému* zobrazí zaťaženie každého procesora, použitú pamäť a swap a teploty
a otáčky ventilátorov, ktoré počítač hlási.

![Okno Monitor systému: stĺpec pre každý procesor, pamäť a swap a dve teploty](shots/system-monitor.svg)
