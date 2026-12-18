# Sudoku

Popunite mrežu tako da svaki redak, svaki stupac i svaki kvadrat 3 × 3 sadrži znamenke od 1 do 9, svaku po jednom.
Odaberite `≡ > Igre > Sudoku`. Svaka se zagonetka stvara iznova i ima točno jedno rješenje.

## Igranje

| Tipka | Što radi |
|---|---|
| Strelice | Pomiču pokazivač (preko ruba prelazi na drugu stranu) |
| `1`–`9` | Upisuje znamenku; ista znamenka ponovno je briše |
| `Del`, `Backspace`, `0` | Prazni ćeliju |
| `Ins`, `P` | Uključuje ili isključuje Olovku: znamenke tada postaju bilješke |
| `Alt+1`–`Alt+9` | Bilješka, u bilo kojem načinu |
| `F3` | Savjet |
| `F6` | Provjeri |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Poništi / ponovi |
| `F2` | Nova zagonetka |
| `F4` | Rekordi |
| `F5` | Postavke |
| `Esc` | Zatvara prozor |

Klik odabire ćeliju. Znamenke same zagonetke podebljane su i ne mogu se mijenjati. Znamenka koja se sukobljava s
drugom u svom retku, stupcu ili kvadratu prikazuje se crveno, a označena je svaka ćelija koja sadrži znamenku pod
pokazivačem.

**Bilješke**: male znamenke u ćeliji (prikazuju se najviše tri; redak ispod mreže navodi sve bilješke ćelije pod
pokazivačem). Upisana znamenka uklanja se iz bilješki oko sebe.

**Savjet** popunjava jednu ćeliju i kaže zašto: jedina znamenka koja u nju stane, ili jedino preostalo mjesto za
znamenku u njezinu retku, stupcu ili kvadratu. **Provjeri** označava pogrešno upisane ćelije, do vašeg sljedećeg
poteza.

## Povratak zagonetki

Zatvorite li prozor, ili izađete iz Navigatora, s nedovršenom zagonetkom, ona se vraća onakva kakvu ste je ostavili
(s bilješkama, vremenom i svime) kad sljedeći put otvorite Sudoku. `F2` umjesto toga pokreće novu.

## Rekordi

Za svaku se težinu čuva deset najboljih vremena. Zagonetka riješena uz savjet ne ulazi na ljestvicu.

## Postavke

| Težina | Što je potrebno za rješavanje |
|---|---|
| Lako | Samo ćelije u koje stane jedna jedina znamenka; zadano je barem 36 znamenki |
| Srednje | I znamenke kojima je ostalo jedno mjesto u retku, stupcu ili kvadratu |
| Teško | Više od toga: parovi, lanci ili isprobavanje znamenke |

OK stvara novu zagonetku. Čuva se u `navigator.ini` kao `difficulty` pod `[plugin_sudoku]`.
