# Drevesa map

Drevo prikazuje mape, mape v njih pa so pod njimi z zamikom.

| Tipka | Kaj naredi |
|---|---|
| `Up`, `Down` | Premikata kazalec |
| `Right` | Odpre mapo in vstopi vanjo |
| `Left` | Gre v mapo, v kateri je |
| `+`, `-` ali `Space` | Odpre ali zapre mapo |
| `*` | Odpre vse mape |
| `Enter` | Izbere mapo |
| `Ctrl+S` | Iskanje: vtipkajte začetek imena; `/` nadaljuje znotraj najdene mape |

Drevo prikazuje skrite mape, kadar jih plošča (`Ctrl+H`).

## Drevo ob plošči

`Ctrl+T` postavi drevo na mesto plošče, ki ni aktivna. Sledi aktivni plošči, plošča pa njemu: ko kazalec obstane
na mapi v drevesu, plošča prikaže to mapo. Če *Samodejno menjaj mapo* na strani [Plošči datotek](settings.md#plošči-datotek)
v nastavitvah ni označeno, to naredi samo `Enter`.

![Drevo map na mestu plošče, s potjo mape in številom datotek pod njo](shots/tree-panel.svg)

## Zamenjava mape

`Alt+T` odpre drevo v oknu, v katerem izberete mapo aktivne plošče. *NovMap* ustvari mapo pod kazalcem, *Osveži*
pa drevo znova prebere.

![Okno Izberi mapo: drevo na levi s kazalcem na src ter njegovi gumbi na desni](shots/change-directory.svg)

## Okno z drevesom

![Okno Drevo map: mape projekta, src odprta in pod kazalcem, ter na dnu število datotek v njej in njihova velikost](shots/tree-window.svg)

*Disk > Drevo map* odpre drevo v lastnem oknu na namizju, ki ostane odprto, medtem ko delate drugje. `Enter` na
mapi tja pošlje aktivno ploščo aktivnega upravitelja datotek. Okno ima svoj meni *Drevo* z ukazi *Osveži*
(`Ctrl+R`), *Hitro iskanje* (`Ctrl+S`) in *Zapri*; zapre ga tudi `Esc`.

## Velikosti map

*Disk > Velikosti map* izmeri mapo aktivne plošče in našteje njeno vsebino po velikosti, da vidite, kaj zaseda
prostor.

![Okno Velikosti map: velikost vsakega vnosa, njegov delež kot stolpec in število vnosov v njem, največji prvi](shots/directory-sizes.svg)

| Tipka | Kaj naredi |
|---|---|
| `Enter`, `Right` | Vstopi v mapo |
| `Backspace`, `Left` | Gre nazaj ven |
| `Ctrl+N`, `Ctrl+S`, `Ctrl+E` | Razvrsti po imenu, velikosti, številu vnosov; ponovno obrne vrstni red |
| `Ctrl+A` | Preklopi med velikostjo vsebine in prostorom, ki ga zaseda na disku |
| `F8`, `Del` | Izbriše, kot v plošči |
| `Ctrl+R` | Znova izmeri |
