# Conexiuni

Cum se pune un panou pe un server și cum sunt păstrate conexiunile pe care le folosiți. Ce este fiecare fel de loc
și celelalte moduri de a ajunge la unul se află în [Alte locuri decât discul](drives.md).

## Managerul de legături

Fiecare element din *Utilitare > Legătură*, cum ar fi *SSH (SFTP)* (`Alt+F11`), deschide conexiunile păstrate
pentru acel protocol în stânga și liniile unei conexiuni în dreapta.

![Caseta Legătură SSH: trei conexiuni salvate în stânga, iar în dreapta numele, gazda, utilizatorul, portul și directorul primei](shots/link-manager.svg)

- Caseta se deschide cu liniile goale. Completați-le și apăsați *Conectare* pentru o conexiune care nu este
  păstrată.
- Alegeți o conexiune din *Salvate* pentru a o pune în linii. Un dublu clic se conectează la ea.
- *Nou* creează o conexiune păstrată, sub un nume pe care îl puteți rescrie. *Salvare* păstrează ce ați schimbat; o
  conexiune schimbată este marcată cu `*`, iar părăsirea ei întreabă dacă să fie salvată. *Ștergere* elimină
  conexiunea.
- *Conectare* trimite panoul activ acolo. Din *Utilitare > Shell la distanță* deschide în schimb un shell într-o
  fereastră.

Liniile sunt cele ale unei [conexiuni](#o-conexiune). Fiecare își amintește ce a conținut înainte; `Down` pe o
linie îi deschide istoricul.

Managerul SSH mai are trei:

- *Opțiuni ssh* sunt transmise lui `ssh` când se deschide un shell la distanță.
- *Redirecționări* stabilește [redirecționările de porturi](#redirecționări-de-porturi) ale conexiunii.
- *Copiere cheie* pune una dintre cheile dumneavoastră publice pe server, astfel încât conexiunile ulterioare să nu
  mai ceară parolă.

Butonul *Configurare* al managerului rclone rulează `rclone config` pentru a configura remote-urile.

## O conexiune

![Caseta Legătură SSH completată: gazda, utilizatorul, portul, directorul și numele, și Salvare în lista de legături](shots/connect.svg)

| Linie | Ce este |
|---|---|
| *Gazdă* | Numele sau adresa serverului. Pentru SSH funcționează un nume `Host` din `~/.ssh/config`, iar ce spune fișierul completează utilizatorul și portul lăsate goale |
| *Utilizator* | Utilizatorul cu care se face conectarea |
| *Port* | Portul, când nu este cel obișnuit al protocolului |
| *Director* | Locul de pe server unde pornește panoul |
| *Nume* | Numele sub care este păstrată conexiunea |

Liniile diferă puțin de la un protocol la altul: o conexiune FTP are *Criptare cu TLS*, care o face FTPS, iar un loc
GVfs/KIO are doar *Nume* și *URI*.

*Salvare în lista de legături* salvează conexiunea sub numele ei, pentru reconectare dintr-un pas.

## Parole și fraze de acces

Parola unui server, sau fraza de acces a unei chei private, este cerută când conexiunea are nevoie de ea. *Salvare
în portchei* o memorează în portcheiul desktopului, ca să nu mai fie cerută. Opțiunea apare doar acolo unde există
un portchei în care s-o păstreze.

## O cheie de gazdă necunoscută

Prima dată când vă conectați la un server SSH, cheia lui de gazdă nu se află în `~/.ssh/known_hosts` și sunteți
întrebat dacă să continuați, așa cum întreabă `ssh`.

![Întrebarea Gazdă SSH necunoscută: gazda, tipul și amprenta cheii ei și butoanele Acceptare, Salvare și Anulare](shots/host-key.svg)

- *Acceptare* are încredere în cheie doar pentru această conexiune.
- *Salvare* o și scrie în `~/.ssh/known_hosts`, ca să nu mai fiți întrebat.
- *Anulare* nu se conectează.

Înainte de a accepta, comparați amprenta afișată cu una primită de la administratorul serverului.

## Redirecționări de porturi

*Redirecționări* din managerul SSH listează redirecționările de porturi ale unei conexiuni. *Adăugare*, *Editare* și
*Ștergere* schimbă lista, care este păstrată împreună cu conexiunea când o salvați.

![Caseta Redirecționări de porturi: două redirecționări locale, una de la distanță și una dinamică SOCKS, cu Adăugare, Editare și Ștergere](shots/port-forwards.svg)

| Fel | Ce face |
|---|---|
| *Local (-L)* | Un port de pe această mașină duce la destinație, atinsă de pe server |
| *De la distanță (-R)* | Un port de pe server duce la destinație, atinsă de pe această mașină |
| *Dinamic, SOCKS (-D)* | Un port de pe această mașină este un proxy SOCKS prin server |

*Adresă de ascultare* și *Port de ascultare* sunt capătul care așteaptă conexiunile, iar *Gazdă destinație* și *Port
destinație* locul unde sunt trimise. O redirecționare dinamică nu are destinație.

## Legături salvate

*Utilitare > Legături salvate* listează într-o singură casetă conexiunile păstrate ale tuturor protocoalelor.
*Conectare* o deschide pe cea de sub cursor, *Editare* o schimbă, *Adăugare* creează una nouă, iar *Ștergere* o
elimină. Schimbările sunt păstrate când ieșiți cu *OK*.

![Caseta Legături salvate: cinci conexiuni prin SFTP, FTP, SMB și S3, fiecare cu numele, protocolul și serverul ei](shots/saved-links.svg)

*Utilitare > Deconectare*, `Alt+H`, închide o conexiune; un panou care o afișa revine pe disc.
