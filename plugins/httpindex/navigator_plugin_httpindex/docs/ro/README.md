# Directoare HTTP

Pluginul Directoare HTTP deschide într-un panou listarea de director a unui server web: paginile pe care Apache, nginx, lighttpd, Caddy sau `python -m http.server` le fac dintr-un director, cum ar fi oglinda unei distribuții, descărcările unui server de compilare sau dosarul partajat al unui coleg. Fișierele lor sunt listate ca ale unui director. `F3` vizualizează unul, `F5` copiază fișiere în afară, în celălalt panou, iar `Enter` intră într-un director.

## Deschiderea unuia

- `Utilitare > Legătură > Director HTTP...` sau *Director HTTP...* sub *Legătură* în lista `Alt+F1`/`Alt+F2`: tastați adresa, de exemplu `https://mirror.example.org/pub/`.
- Din linia de comandă, la pornire: `nav https://mirror.example.org/pub/`.

`Alt+H` (Deconectare) îl închide, ca pe orice legătură.

## Ce se afișează

Numele provin din legăturile paginii: fiecare legătură către ceva din acel director este o intrare, iar una care se termină în `/` este un director. Legăturile către alte locuri, legăturile de sortare ale paginii și directorul ei părinte sunt omise. Ora și dimensiunea sunt cele pe care le arată pagina. Multe servere rotunjesc dimensiunea (`12K`), așa că dimensiunile din panou pot fi aproximative; dimensiunea folosită la vizualizare sau copiere este cea exactă a serverului.

`F3` citește un fișier mare bucată cu bucată când serverul permite, așa că un fișier mare se deschide imediat. Altfel, fișierul este adus mai întâi în întregime. Nu se poate scrie nimic: copierea în panou, ștergerea, redenumirea și crearea de directoare sunt estompate.

## Parole

Un server care cere o parolă are nevoie de un nume de utilizator în adresă: `https://ann@files.example.org/private/`. Navigator cere apoi parola, iar *Salvare în portchei* o păstrează în portcheiul desktopului. Ea este trimisă doar acelui server și nu este transmisă mai departe acolo unde serverul redirecționează.

Preferați adresele `https://` pentru tot ce are nevoie de o parolă: prin `http://` parola circulă necriptată.
