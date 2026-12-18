# Etichete

Pluginul tags vă permite să puneți pe fișiere și directoare etichete cu cuvinte proprii („serviciu”, „facturi”, „de
citit”) și să le găsiți din nou după etichetă. Etichetele sunt cele pe care le folosește Dolphin din KDE: sunt păstrate
odată cu fiecare fișier, în atributul extins `user.xdg.tags`, astfel că o etichetă pusă în Navigator apare în Dolphin
și invers, iar ele călătoresc cu fișierul când acesta este copiat sau mutat pe un disc de același fel.

## Afișarea etichetelor

- Un nume cu etichete are un `•` după el în panouri.
- Caseta *Configurare coloane* (`Alt+K`) are pentru vizualizarea detaliată o coloană *Etichete*, inițial dezactivată,
  care listează etichetele fiecărui fișier.
- `Alt+B` (ordinea de sortare) are *după etichete*: întâi fișierele cu etichete, grupate după etichetele lor, la
  sfârșit cele fără etichete.

## Etichetare fișiere

Selectați fișierele (sau puneți cursorul pe unul) și alegeți `Utilitare > Pluginuri > Etichete de fișiere > Etichetare...`
sau *Etichete...* din meniul de clic dreapta al panoului (sub *Pluginuri*). Caseta arată etichetele comune tuturor
fișierelor, separate prin virgule. Modificați-le și apăsați `Enter`:

- o etichetă pe care o adăugați este adăugată la fiecare fișier selectat;
- o etichetă pe care o eliminați este scoasă de pe fiecare fișier selectat;
- celelalte etichete ale fiecărui fișier rămân neatinse.

Golirea liniei scoate etichetele comune. O etichetă nu poate conține virgulă.

Etichetele sunt scrise așa cum sunt scrise atributele fișierelor (`Alt+E`), deci un plugin care vă păzește fișierele
poate refuza scrierea, iar *Ca root* este oferit acolo unde nu aveți permisiune. `Fișier > Anulare` (`Ctrl+Z`) pune
etichetele înapoi cum erau.

## Căutare după etichetă

`Utilitare > Pluginuri > Etichete de fișiere > Căutare după etichetă...` cere o etichetă și listează fiecare fișier și
director de sub directorul panoului care o are, indiferent de majuscule sau minuscule (`Red` găsește `red`). Lista
este o listă de rezultate ale căutării, ca a funcției *Căutare fișier*: lucrați cu fișierele ca în orice panou, iar
`..` vă duce înapoi.

## Unde funcționează etichetele

Doar pe fișierele de pe discul acestui calculator și doar acolo unde sistemul de fișiere păstrează atribute extinse.
Sistemele de fișiere obișnuite ale Linux o fac (ext4, Btrfs, XFS și tmpfs pe nucleele recente); unitățile FAT și
exFAT nu, și nici unele partajări de rețea. Un fișier de acolo pur și simplu nu are etichete. Nici arhivele și
panourile la distanță nu au.
