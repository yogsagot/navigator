# Casete de dialog

O casetă de dialog reține tastatura până când o închideți.

## Taste într-o casetă de dialog

| Tastă | Ce face |
|---|---|
| `Tab`, `Shift+Tab` | Merge la controlul următor sau anterior |
| `Alt` și o literă evidențiată | Merge la controlul cu acea literă |
| `Enter` | Apasă butonul implicit, cel marcat cu săgeți |
| `Esc` | Închide caseta fără a face nimic |
| `Space` | Bifează o casetă sau alege un buton radio |
| `Down` pe o linie cu un `↓` alături | Deschide istoricul liniei |
| `F1` | Afișează ajutorul pentru această casetă |

Într-o listă de istoric, `Enter` preia o intrare, iar `Del` o uită.

## Alegerea unui fișier

Mai multe comenzi cer un fișier cu aceeași casetă: numele pe o linie, iar sub ea fișierele și directoarele locului
examinat.

![Caseta Deschidere fișier: o linie pentru nume, directoarele în stânga și fișierele în dreapta](shots/file-dialog.svg)

- *Nume* este numele fișierului. Puteți tasta o cale întreagă. Un nume cu `*` sau `?`, ori numele unui director,
  listează acele fișiere în loc să aleagă unul.
- *Fișiere* listează fișierele care se potrivesc. Literele tastate acolo găsesc un nume care începe cu ele.
- *Directoare* listează directoarele; `Enter` pe unul intră în el.
- Panoul de jos afișează calea, precum și mărimea și data fișierului de sub cursor.
- *OK*, sau `Enter` pe un fișier, îl alege.

`Left` și `Right` trec între liste și butoane.
