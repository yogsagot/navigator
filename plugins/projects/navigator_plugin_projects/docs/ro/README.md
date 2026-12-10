# Proiecte

![Un proiect: arborele directorului său în stânga, două fișiere în file și textul celui de-al doilea](shots/project.svg)

*Fișier > Proiecte > Deschidere* alege un director dintr-un [arbore](../trees.md#schimbarea-directorului) și îl deschide ca
proiect: o fereastră de editor cu fișierele directorului într-un arbore în stânga și câte o filă pentru fiecare fișier
deschis deasupra textului. Directorul poate fi pe disc sau oriunde ajunge un panou, cum ar fi un server SFTP, o arhivă
sau un container; un fișier de pe altă unitate este adus și pus înapoi când îl salvați, așa cum face `F4` acolo.

| Tastă sau mouse | Ce face |
|---|---|
| `Enter` sau un dublu clic pe un fișier din arbore | Îl deschide într-o filă, sau îi aduce fila în față |
| `Enter` pe un director, `+`, `-` | Deschide sau închide ramura |
| `Alt+F1` | Trece între arbore și text |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Fila următoare, cea dinainte |
| Un clic pe o filă | Arată fișierul ei |
| Un clic pe `×` al unei file | O închide; întreabă mai întâi dacă textul a fost modificat |
| Tragerea unei file | O mută de-a lungul benzii |
| Un clic dreapta pe o filă | *Închide*, *Închide toate*, *Închide celelalte* |
| Tragerea liniei dintre arbore și text | Lărgește sau îngustează arborele; un dublu clic îl readuce cum era |
| `Ctrl+R`, `Ctrl+H` în arbore | Recitește arborele; arată sau ascunde fișierele care încep cu punct |

Fiecare filă își păstrează propriul cursor, bloc, marcaje și istoric de anulare, iar `F2`, căutarea și meniul
*Editare* lucrează asupra filei afișate. `Ctrl+F2` salvează toate filele modificate. La închiderea ferestrei sunteți
întrebat pe rând despre fiecare fișier modificat.

*Fișier > Proiecte > Listă* enumeră proiectele deschise anterior, cele mai noi primele, așa cum face lista fișierelor
editate anterior (`Space` fixează unul, `Delete` îl uită). Un proiect se redeschide așa cum l-ați lăsat: filele sale,
cea afișată, locul din fiecare fișier, lățimea arborelui și ramurile deschise. Ultimele cinci proiecte deschise sunt
enumerate și la sfârșitul meniului *Proiecte* însuși, numerotate de la `1` la `5`.
