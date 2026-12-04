# Stromy adresárov

Strom zobrazuje adresáre a pod nimi odsadene adresáre, ktoré obsahujú.

| Kláves | Čo robí |
|---|---|
| `Up`, `Down` | Posúvajú kurzor |
| `Right` | Otvorí adresár a vstúpi doň |
| `Left` | Prejde do adresára, v ktorom je |
| `+`, `-` alebo `Space` | Otvorí alebo zatvorí adresár |
| `*` | Otvorí všetky adresáre |
| `Enter` | Vyberie adresár |
| `Ctrl+S` | Hľadanie: napíšte začiatok názvu; `/` pokračuje vnútri nájdeného adresára |

Strom zobrazuje skryté adresáre, keď ich zobrazuje panel (`Ctrl+H`).

## Strom vedľa panela

`Ctrl+T` zobrazí strom na mieste panela, ktorý nie je aktívny. Strom sleduje aktívny panel a panel sleduje strom:
keď sa kurzor v strome zastaví na adresári, panel zobrazí tento adresár. Ak na stránke
[Panely súborov](settings.md#panely-súborov) v nastaveniach nie je začiarknuté *Automaticky zmeniť adresár*, robí
to iba `Enter`.

![Strom adresárov na mieste panela, s cestou adresára a počtom jeho súborov pod ním](shots/tree-panel.svg)

## Zmena adresára

`Alt+T` otvorí strom v okne, v ktorom sa vyberá adresár aktívneho panela. *NovAd* vytvorí adresár pod
kurzorom a *Znova* načíta strom znova.

![Okno Vybrať adresár: vľavo strom s kurzorom na src a vpravo jeho tlačidlá](shots/change-directory.svg)

## Okno stromu

![Okno Strom adresárov: adresáre projektu, src otvorený a pod kurzorom, a dole počet súborov v ňom a ich veľkosť](shots/tree-window.svg)

*Disk > Strom adresárov* otvorí strom vo vlastnom okne na pracovnej ploche, ktoré zostane otvorené, kým pracujete
inde. `Enter` na adresári pošle aktívny panel aktívneho správcu súborov tam. Okno má vlastnú ponuku *Strom* s
položkami *Načítať znova* (`Ctrl+R`), *Rýchle hľadanie* (`Ctrl+S`) a *Zavrieť*; zatvára ho aj `Esc`.

## Veľkosti adresárov

*Disk > Veľkosti adresárov* zmeria adresár aktívneho panela a vypíše jeho obsah podľa veľkosti, aby ste videli,
čo zaberá miesto.

![Okno Veľkosti adresárov: veľkosť každej položky, jej podiel ako pruh a počet položiek v nej, najväčšie prvé](shots/directory-sizes.svg)

| Kláves | Čo robí |
|---|---|
| `Enter`, `Right` | Vstúpi do adresára |
| `Backspace`, `Left` | Vráti sa von |
| `Ctrl+N`, `Ctrl+S`, `Ctrl+E` | Zoradí podľa názvu, veľkosti, počtu položiek; opakovaním obráti poradie |
| `Ctrl+A` | Prepne medzi veľkosťou obsahu a miestom zabraným na disku |
| `F8`, `Del` | Odstráni, ako v paneli |
| `Ctrl+R` | Zmeria znova |
