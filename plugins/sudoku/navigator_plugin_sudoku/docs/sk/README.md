# Sudoku

Vyplňte mriežku tak, aby každý riadok, každý stĺpec a každý štvorec 3 × 3 obsahoval číslice 1 až 9, každú raz.
Zvoľte `≡ > Hry > Sudoku`. Každá úloha sa vytvorí nanovo a má práve jedno riešenie.

## Ako hrať

| Kláves | Čo robí |
|---|---|
| Šípky | Posúvajú kurzor (cez okraj dokola na druhú stranu) |
| `1`–`9` | Zapíše číslicu; tá istá číslica znova ju vymaže |
| `Del`, `Backspace`, `0` | Vymaže políčko |
| `Ins`, `P` | Ceruzka zapnutá alebo vypnutá: číslice sa potom zapisujú ako poznámky |
| `Alt+1`–`Alt+9` | Poznámka, v ktoromkoľvek režime |
| `F3` | Rada |
| `F6` | Kontrola |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Späť / Znova |
| `F2` | Nová hra |
| `F4` | Rekordy |
| `F5` | Nastavenie |
| `Esc` | Zatvorí okno |

Kliknutie vyberie políčko. Vlastné číslice úlohy sú tučné a nedajú sa zmeniť. Číslica, ktorá koliduje s inou vo svojom
riadku, stĺpci alebo štvorci, sa zobrazí červenou a každé políčko s číslicou pod kurzorom je označené.

**Poznámky**: malé číslice v políčku (zobrazia sa najviac tri; riadok pod mriežkou vypíše všetky poznámky políčka pod
kurzorom). Zapísaná číslica sa odstráni z poznámok okolo.

**Rada** vyplní jedno políčko a povie prečo: je to jediná číslica, ktorá sa doň hodí, alebo jediné zostávajúce miesto
pre číslicu v jej riadku, stĺpci alebo štvorci. **Kontrola** označí zle vyplnené políčka, až do vášho ďalšieho ťahu.

## Návrat k úlohe

Zatvorte okno alebo ukončite Navigator s nedokončenou úlohou a pri ďalšom otvorení Sudoku sa vráti tak, ako ste ju
nechali (s poznámkami, časom a všetkým). `F2` namiesto toho začne novú.

## Rekordy

Pre každú obtiažnosť sa uchováva desať najlepších časov. Úloha vyriešená s radou sa do poradia nezaradí.

## Nastavenie

| Obtiažnosť | Čo si riešenie vyžaduje |
|---|---|
| Ľahký | Len políčka, do ktorých sa hodí jediná číslica; zadaných aspoň 36 číslic |
| Stredná | Aj číslice, ktorým zostalo jediné miesto v riadku, stĺpci alebo štvorci |
| Ťažká | Viac než to: dvojice, reťazce alebo skúšanie číslice |

OK vytvorí novú úlohu. Uchováva sa v `navigator.ini` ako `difficulty` v sekcii `[plugin_sudoku]`.
