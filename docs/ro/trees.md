# Arbori de directoare

Un arbore afișează directoarele, cu cele din interiorul lor indentate dedesubt.

| Tastă | Ce face |
|---|---|
| `Up`, `Down` | Mută cursorul |
| `Right` | Deschide directorul și intră în el |
| `Left` | Merge în directorul în care se află |
| `+`, `-` sau `Space` | Deschide sau închide directorul |
| `*` | Deschide toate directoarele |
| `Enter` | Alege directorul |
| `Ctrl+S` | Căutare: tastați începutul unui nume; `/` continuă în interiorul directorului găsit |

Un arbore afișează directoarele ascunse atunci când le afișează și panoul (`Ctrl+H`).

## Arborele de lângă un panou

`Ctrl+T` pune un arbore în locul panoului care nu este activ. Arborele urmărește panoul activ, iar panoul îl
urmărește pe el: când cursorul se oprește pe un director din arbore, panoul afișează acel director. Dacă
*Schimbare automată director* este debifată pe pagina [Panouri de fișiere](settings.md#panouri-de-fișiere) a setărilor,
doar `Enter` face acest lucru.

![Arborele de directoare în locul unui panou, cu calea directorului și fișierele lui numărate dedesubt](shots/tree-panel.svg)

## Schimbarea directorului

`Alt+T` deschide un arbore într-o casetă de dialog, din care alegeți directorul panoului activ. *Dir nou* creează
un director sub cursor, iar *Recitire* recitește arborele.

![Caseta Alegere director: arborele în stânga cu cursorul pe src și butoanele ei în dreapta](shots/change-directory.svg)

## Fereastra arborelui

![Fereastra Arbore de directoare: directoarele proiectului, src deschis și sub cursor, iar jos numărul de fișiere din el și mărimea lor](shots/tree-window.svg)

*Disc > Arbore de directoare* deschide arborele într-o fereastră proprie pe desktop, care rămâne deschisă cât timp
lucrați în altă parte. `Enter` pe un director trimite acolo panoul activ al managerului de fișiere activ. Fereastra
are propriul meniu *Arbore*, cu *Recitire* (`Ctrl+R`), *Căutare rapidă* (`Ctrl+S`) și *Închide*; `Esc` o închide
și el.

## Mărimile directoarelor

*Disc > Mărimi directoare* măsoară directorul panoului activ și listează conținutul lui după mărime, ca să vedeți
ce ocupă spațiul.

![Fereastra Mărimi directoare: mărimea fiecărei intrări, partea ei ca bară și câte intrări conține, cele mai mari primele](shots/directory-sizes.svg)

| Tastă | Ce face |
|---|---|
| `Enter`, `Right` | Intră într-un director |
| `Backspace`, `Left` | Iese înapoi |
| `Ctrl+N`, `Ctrl+S`, `Ctrl+E` | Sortează după nume, mărime, număr de intrări; din nou inversează |
| `Ctrl+A` | Comută între mărimea conținutului și spațiul ocupat pe disc |
| `F8`, `Del` | Șterge, ca într-un panou |
| `Ctrl+R` | Măsoară din nou |
