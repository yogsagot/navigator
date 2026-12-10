# Stromy adresářů

Strom zobrazuje adresáře a pod nimi odsazeně adresáře, které obsahují.

| Klávesa | Co dělá |
|---|---|
| `Up`, `Down` | Posouvají kurzor |
| `Right` | Otevře adresář a vstoupí do něj |
| `Left` | Přejde do adresáře, ve kterém je |
| `+`, `-` nebo `Space` | Otevře nebo zavře adresář |
| `*` | Otevře všechny adresáře |
| `Enter` | Vybere adresář |
| `Ctrl+S` | Hledání: napište začátek názvu; `/` pokračuje uvnitř nalezeného adresáře |

Strom zobrazuje skryté adresáře, když je zobrazuje panel (`Ctrl+H`).

## Strom vedle panelu

`Ctrl+T` umístí strom na místo panelu, který není aktivní. Strom sleduje aktivní panel a panel sleduje strom:
když kurzor ve stromu spočine na adresáři, panel tento adresář zobrazí. Když je na stránce
[Souborové panely](settings.md#souborové-panely) v nastavení zrušeno zaškrtnutí volby *Automatická změna adresáře*,
dělá to jen `Enter`.

![Strom adresářů na místě panelu, pod ním cesta k adresáři a počet jeho souborů](shots/tree-panel.svg)

## Změna adresáře

`Alt+T` otevře strom v dialogovém okně, ve kterém se vybírá adresář aktivního panelu. *Vytvořit* vytvoří adresář
pod kurzorem a *Obnovit* strom znovu načte.

![Dialogové okno Vybrat adresář: vlevo strom s kurzorem na src, vpravo jeho tlačítka](shots/change-directory.svg)

## Okno stromu

![Okno Strom adresářů: adresáře projektu, src otevřený a pod kurzorem, dole počet souborů v něm a jejich velikost](shots/tree-window.svg)

*Disk > Strom adresářů* otevře strom ve vlastním okně na ploše, které zůstává otevřené, zatímco pracujete jinde.
`Enter` na adresáři pošle tam aktivní panel aktivního správce souborů. Okno má vlastní nabídku *Strom* s položkami
*Obnovit* (`Ctrl+R`), *Rychlé hledání* (`Ctrl+S`) a *Zavřít*; zavře je i `Esc`.
