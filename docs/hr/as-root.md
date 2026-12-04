# Rad kao root

Kada se korak na vašem disku odbije jer nemate dopuštenje, Navigator ga može ponoviti kao root. Lozinku traži
preko `sudo` ili prepušta pitanje programu `pkexec`. Lozinka se ne pamti, ali root pristup ostaje otvoren nekoliko
minuta nakon posljednjeg koraka i zatvara se kada se Navigator zatvori.

## Pitanje Kao root

Kada se kopiranje, premještanje, brisanje, preimenovanje, stvaranje mape ili veze, promjena atributa, spremanje u
uređivaču ili čitanje datoteke odbije, poruka nudi *Kao root*: pokraj *Preskoči* i *Odustani* kada ima još
datoteka s kojima se može nastaviti, kao pri kopiranju ili brisanju, a inače samo pokraj *Odustani*. Izaberite
to, upišite lozinku i korak se ponavlja kao root -- kao i svaki sljedeći korak iste radnje, bez ponovnog pitanja.

Ulazak u mapu koju ne smijete čitati postavlja isto pitanje. Kada se odgovori, ploča ispisuje mapu kao root:
njezina se putanja prikazuje kao `root:///path`, a kopiranje, brisanje, pregledavanje, uređivanje i ostalo
radi tu kao i bilo gdje drugdje. Naredbe koje bi se izvodile kao vi, a ne kao root, poput *U ploču* i *Prikaži
čvrste veze*, tu su prikazane sivo. Penjanje u mapu koju smijete čitati vraća ploču na disk.

## Root pristup

*Alati > Dobij root pristup* jednom traži lozinku i drži root pristup otvorenim: dok se ne zatvori, mapa koju ne
smijete čitati otvara se kao root bez pitanja, a [konzola](console.md) pokreće root ljusku koja prati ploču. Dok
je otvoren, *ROOT* se prikazuje na traci izbornika pokraj sata, a na traci tipki kada je traka izbornika skrivena
ili je prikazana konzola.

*Alati > Zatvori root pristup* -- ista stavka, preimenovana dok je root pristup otvoren -- ili klik na *ROOT*
zatvara ga: ploče koje su pregledavale kao root vraćaju se na disk, a konzola se vraća na vašu ljusku.

Root pristup se zatvara i sam nakon što se neko vrijeme nije koristio, a uvijek kada se Navigator zatvori.

## Postavke

Na stranici [Sustav](settings.md#sustav) u postavkama:

- *Root pristup* bira kako postati root: *Auto* koristi `sudo`, a inače `pkexec`; *sudo* i *pkexec* koriste samo
  taj; *Nikad ne nudi* to isključuje. Uz *Nikad ne nudi*, ili kada nije instaliran nijedan program, ništa ne nudi
  *Kao root*.
- *Drži root otvoren* je koliko minuta root pristup ostaje otvoren nakon posljednjeg koraka. S `0` se zatvara čim
  svaka radnja završi.

Ako Navigator već radi kao root, ništa se ne nudi: svaki je korak root-ov.
