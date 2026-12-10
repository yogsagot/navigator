# Projekty

![Projekt: strom jeho priečinka vľavo, dva súbory na kartách a text toho druhého](shots/project.svg)

*Súbor > Projekty > Otvoriť* vyberie priečinok zo [stromu](../trees.md#zmena-adresára) a otvorí ho ako projekt:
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
