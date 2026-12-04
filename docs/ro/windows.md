# Ferestre

Managerii de fișiere, vizualizatoarele, editoarele și instrumentele se deschid fiecare într-o fereastră proprie pe
desktop. Meniul *Fereastră* le aranjează.

## Lucrul cu ferestrele

| Tastă | Ce face |
|---|---|
| `F9` | Merge la fereastra următoare |
| `Shift+F9` | Merge la fereastra anterioară |
| `Alt+0` | Listează ferestrele |
| `Alt+Z` | Mărește fereastra la tot desktopul, și înapoi |
| `Ctrl+F5` | Mută fereastra cu săgețile sau o redimensionează cu `Shift` și săgețile; `Enter` o păstrează, `Esc` o pune înapoi |
| `Ctrl+F4` | Închide fereastra |

*Fereastră > Mozaic* și *Cascadă* aranjează toate ferestrele deodată, iar *Închide toate* le închide pe toate. Cu
mouse-ul, trageți o fereastră de marginea de sus, redimensionați-o de colțul din dreapta jos și faceți clic pe o
fereastră pentru a o aduce în față.

Fiecare fereastră are un număr, afișat în lista ferestrelor.

## Două vederi ale aceluiași text

*Fereastră > Vedere nouă*, sau *Editare > Fișier > Vedere nouă*, deschide o a doua fereastră pe textul editorului
din față. Ambele afișează același text: ce tastați într-una apare în cealaltă și au un singur istoric de anulare și
o singură salvare. Fiecare are propriul cursor, propria derulare și propriul bloc, astfel încât puteți lucra
simultan în două locuri ale unui fișier lung.

## Operații în fundal

O copiere, o mutare sau o ștergere poate fi trimisă în fundal cu *Fundal* din caseta ei de progres. Un procent pe
bara de meniu arată apoi cât a avansat, iar un `?` că așteaptă un răspuns. *Fereastră > Operație în fundal*, sau un
clic pe procent, readuce caseta de progres; când rulează mai multe operații, le listează întâi, cele mai vechi
primele, cu cursorul pe una care așteaptă un răspuns.

## Salvarea desktopului

*Opțiuni > Salvare desktop* păstrează ferestrele deschise: fiecare manager de fișiere cu directoarele, modurile de
afișare și sortarea panourilor lui, fiecare editor pe fișierul și locul lui, fiecare vizualizator pe fișierul și
locul lui, fiecare tabel pe înregistrarea lui, fereastra arborelui, fereastra Volume, calculatorul, calendarul și
poziția fiecărei ferestre. *Opțiuni > Încărcare desktop* închide ferestrele deschise acum și le readuce pe cele
păstrate; panoul activ rămâne în directorul în care se află acum, cu excepția cazului în care *Păstrare director*
este bifată pe pagina [Pornire](settings.md#pornire) a setărilor. Cu *Salvare automată desktop* bifată acolo,
desktopul este salvat la ieșire și readus la următoarea pornire; directoarele date pe
[linia de comandă](command-line.md) au prioritate față de cele salvate.

## Lista ferestrelor

`Alt+0`, sau *Fereastră > Listă*, listează ferestrele deschise, cea din față prima.

![Caseta Manager de ferestre cu patru ferestre: un editor, un vizualizator, calculatorul și managerul de fișiere](shots/window-list.svg)

- *OK*, sau `Enter`, merge la fereastra de sub cursor.
- O cifră merge direct la fereastra cu acel număr.
- *Închide* închide fereastra de sub cursor. Lista rămâne deschisă, ca să puteți închide mai multe.
- *Anulare* lasă totul așa cum este.

## Paleta de comenzi

`Alt+Shift+P`, sau *Paletă de comenzi* din meniul `≡`, listează toate comenzile care se aplică acolo unde vă
aflați: elementele meniurilor, printre ele și cele ale ferestrei active, precum și comenzile pe care le rulează
doar o tastă. Fiecare este afișată cu tasta ei, iar una care nu poate rula acum este afișată în gri.

![Paleta de comenzi cu „copy” tastat și cele trei comenzi care se potrivesc](shots/command-palette.svg)

Tastați câteva litere dintr-o comandă, în ordine, pentru a restrânge lista. `Enter` rulează comanda de sub cursor,
iar `Esc` închide lista.
