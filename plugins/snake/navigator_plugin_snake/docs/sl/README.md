# Kača

Vodite kačo po polju do hrane. Vsak grižljaj jo podaljša za en člen in prinese točke; trk v zid ali vase konča igro.
Izberite `≡ > Igre > Kača`.

## Igranje

Igra čaka na prvo puščico. Nato se kača premika v smeri, v katero ste jo nazadnje obrnili:

| Tipka | Kaj naredi |
|---|---|
| Puščice | Zavoj. Dva hitra zavoja se ohranita oba, zato tesen obrat uspe; zavoj naravnost nazaj se prezre |
| `Space`, `F3` | Pavza ali nadaljevanje (tudi puščica nadaljuje) |
| `F2` | Nova igra |
| `F4` | Najboljši rezultati |
| `F5` | Nastavitve igre |
| `Esc` | Zapre okno |

Igra se sama ustavi, kadar preklopite v drugo okno. Nad poljem so prikazani točke, dolžina kače, hitrost in dosedanji
rekord. Zapolnite vse polje in zmagate.

## Točkovanje

Grižljaj prinese toliko točk, kolikor je hitrost (od 1 do 9), z zidovi dvakrat toliko: hitrejše in težje igre
prinesejo več.

## Najboljši rezultati

Hrani se deset najboljših iger, posebej z zidovi in brez njih. Igra, ki je dovolj dobra za seznam, vas vpraša za ime.

## Nastavitve igre

| Izbira | Kaj naredi |
|---|---|
| Hitrost | Od 1 (najpočasneje) do 9 |
| Zidovi | Z njimi rob polja konča igro. Brez, kača pride ven na drugi strani (za pol točk) |

OK začne novo igro. Obe se hranita v `navigator.ini` pod `[plugin_snake]` (`speed`, `walls`).
