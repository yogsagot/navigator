# Linia de comandă și consola

Sub panouri se află o linie de comandă, iar în spatele ferestrelor o consolă: un terminal în care rulează shell-ul
dumneavoastră.

## Linia de comandă

Tot ce tastați cât timp tastatura este la un panou ajunge în linia de comandă. `Enter` o rulează în shell, în
directorul panoului activ, iar rezultatul apare în consolă.

![Linia de comandă cu „cat s” tastat și lista celor două nume care îl completează](shots/completion.svg)

| Tastă | Ce face |
|---|---|
| `Enter` | Rulează comanda |
| `Ctrl+Enter` | Pune pe linie numele fișierului de sub cursor |
| `Ctrl+E`, `Ctrl+X` | Readuce comanda anterioară și pe cea următoare |
| `Tab` | Completează cuvântul tastat, când linia are text |
| `Esc` | Golește linia |

Cât timp linia are text, `Left`, `Right`, `Home` și `End` o editează. `Enter` pe un program dintr-un panou îl rulează.

După o comandă, panourile își citesc din nou directoarele, iar panoul activ urmează shell-ul dacă acea comandă a
schimbat directorul.

## Consola

`Ctrl+O` ascunde ferestrele și afișează consola; `Ctrl+O` din nou le readuce. Cât timp ferestrele sunt ascunse,
tastele ajung la shell sau la programul care rulează în el.

![Consola: două comenzi tastate la promptul shell-ului, ls -l și git status --short, cu rezultatul lor, și linia de comandă jos](shots/console.svg)

`Shift+PgUp` și `Shift+PgDn` derulează înapoi prin ce a afișat consola, iar `Shift+Up` și `Shift+Down` derulează
câte o linie.

Cât timp un program rulează în consolă, el primește fiecare tastă, inclusiv `F1` și `F10`; ieșiți mai întâi din
program în felul lui.

## O comandă într-o fereastră

O comandă poate rula într-o fereastră proprie, alături de panouri, în loc de consolă. Începeți linia de comandă
cu `&` sau apăsați `Shift+Enter` în loc de `Enter`.

![Un shell la distanță într-o fereastră intitulată ssh backup@files.example.org: mesajul de întâmpinare al serverului și o comandă df cu rezultatul ei](shots/command-window.svg)

Programul din fereastră primește fiecare tastă, cu excepția celor care aduc în față o altă fereastră. Când se
încheie, fereastra își păstrează rezultatul, iar titlul ei spune cum s-a încheiat; `Esc` sau `Enter` o închide.
Închiderea ferestrei cât timp programul rulează încheie programul.

*Utilitare > Shell la distanță* deschide într-o astfel de fereastră un shell pe un server, într-un container sau pe
un dispozitiv.

## Executarea unei comenzi

*Fișier > Executare comandă SO* cere o comandă pe o linie care are în comun istoricul cu linia de comandă.

- *Într-o fereastră* o rulează într-o fereastră proprie, nu în consolă.
- *Mărită* deschide acea fereastră peste tot desktopul.
- *Modală* păstrează tastatura în acea fereastră până când este închisă.

## Istoricul comenzilor

`Alt+F8`, sau *Utilitare > Istoric comenzi*, listează comenzile pe care le-ați tastat, cea mai nouă ultima.

![Caseta Istoric comenzi: șase comenzi, prima marcată ca păstrată, și butoanele Rulare, Inserare, Editare, Ștergere și Anulare](shots/command-history.svg)

- *Rulare*, sau `Enter`, rulează comanda de sub cursor.
- *Inserare* o pune pe linia de comandă fără a o rula.
- *Editare* o modifică într-o casetă; comanda modificată devine cea mai nouă.
- *Ștergere*, sau `Del`, o elimină din istoric.

Tastarea în listă ajunge în linia *Filtru* de deasupra ei, iar lista afișează doar comenzile care conțin textul, indiferent de majuscule; `Esc` îl golește, la fel și *X* de alături.

*Utilitare > Căutare fuzzy în istoric*, `Alt+Shift+F8`, caută cu `fzf` în comenzile tastate aici și în shell.

## Istoricul fișierelor

`Alt+PgDn` listează fișierele vizualizate anterior, iar `Alt+PgUp` fișierele editate anterior; în meniul *Utilitare*
ele sunt *Istoric vizualizare fișiere* și *Istoric editare fișiere*. *Deschide* deschide din nou fișierul de sub
cursor, iar *Ștergere intrare* îl elimină din listă.
