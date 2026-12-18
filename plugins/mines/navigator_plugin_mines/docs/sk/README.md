# Míny

Hra mínové pole: niektoré políčka poľa skrývajú míny. Otvorte každé políčko, ktoré nie je mína; otvorené políčko
ukáže, koľko mín sa ho dotýka. Otvoríte mínu a hra je prehratá. Zvoľte `≡ > Hry > Míny`.

## Ako hrať

Vaše prvé políčko nikdy nie je mína a otvorí oblasť, od ktorej môžete začať. Políčko bez mín okolo otvorí aj svojich
susedov. Políčko, ktorým ste si istí, označte vlajkou; počítadlo nad poľom ukazuje zostávajúce míny mínus vaše vlajky.

| Myš | Čo robí |
|---|---|
| Ľavé tlačidlo | Otvorí políčko. Na otvorenom čísle, okolo ktorého sú položené všetky vlajky, otvorí všetky ostatné políčka okolo neho |
| Pravé tlačidlo | Označí políčko vlajkou; znova, otáznik (pozri *Nastavenie*); znova, nič |
| Stredné tlačidlo | Otvorí okolie otvoreného čísla, ako to na ňom robí ľavé tlačidlo |

| Kláves | Čo robí |
|---|---|
| Šípky, `Home`, `End`, `PgUp`, `PgDn` | Posúvajú kurzor |
| `Space`, `Enter` | Otvorí políčko alebo okolie otvoreného čísla |
| `F`, `Ins` | Vlajka, otáznik, nič |
| `F2` | Nová hra |
| `F4` | Najlepšie časy |
| `F5` | Nastavenie |
| `Esc` | Zatvorí okno |

Hodiny sa spustia prvým políčkom a zastavia sa, kým ste v inom okne.

## Najlepšie časy

Pre každé pole sa uchováva desať najlepších časov. Čas, ktorý je dosť dobrý na zoznam, sa opýta na vaše meno.

## Nastavenie

| Voľba | Čo robí |
|---|---|
| Pole | Začiatočník (9 × 9, 10 mín), Pokročilý (16 × 16, 40 mín), Expert (30 × 16, 99 mín) alebo Vlastné |
| Šírka, Výška, Míny | Vlastné pole: šírka 5 až 30, výška 5 až 16, aspoň jedna mína a jedno voľné políčko |
| Otázniky | Druhé kliknutie pravým tlačidlom na vlajku z nej urobí otáznik; keď je vypnuté, vlajku odstráni |

OK spustí novú hru. Uchovávajú sa v `navigator.ini` v sekcii `[plugin_mines]`.
