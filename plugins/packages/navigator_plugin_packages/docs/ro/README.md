# Pachete

Pluginul packages vă spune din ce pachet instalat provine un fișier și vă permite să răsfoiți ce a instalat fiecare
pachet. Citește baza de date de pachete a sistemului însuși: a lui dpkg pe Debian și Ubuntu, a lui pacman pe Arch, a
lui rpm pe Fedora și openSUSE.

## Coloana Pachet

Caseta *Configurare coloane* (`Alt+K`) are pentru vizualizarea detaliată o coloană *Pachet*, dezactivată la început:
pachetul care a instalat fiecare fișier. Fișierele pe care nu le-a instalat niciun pachet și directoarele pe care le
împart mai multe pachete nu afișează nimic. `Alt+B` (ordinea de sortare) are *după pachet*.

Prima dată când coloana este afișată, baza de date de pachete este citită în fundal, ceea ce durează câteva secunde pe
un sistem cu multe pachete; coloana se completează când s-a terminat. Este recitită doar după ce se instalează sau se
elimină pachete.

## Pachetul acestui fișier

*Pachetul acestui fișier* din meniul de clic dreapta al unui fișier (sub *Pluginuri*) spune ce pachet l-a instalat, cu
versiunea lui, și se oferă să listeze toate fișierele acelui pachet ca listă de căutare, pentru a le vizualiza sau
copia; `..` revine la director.

Pe un sistem în care `/bin` este o legătură către `/usr/bin`, un fișier este găsit indiferent care dintre cele două căi
a fost listată de pachetul său.

## Pachete instalate

`Utilitare > Legătură > Pachete instalate...` sau adresa `pkg:///` deschide un panou cu fiecare pachet instalat, cu
dimensiunea lui instalată. Într-un pachet se află fișierele pe care le-a instalat, în directoarele lor, așa cum sunt
acum pe disc: `F3` vizualizează unul, iar `F5` îl copiază în afară. Nimic nu poate fi modificat acolo.

În acel panou, *Salt la fișierul de pe disc* din meniul de clic dreapta (sub *Pluginuri*) duce panoul la fișierul
respectiv, acolo unde se află de fapt.
