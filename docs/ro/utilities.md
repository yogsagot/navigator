# Utilitare

## Listă de procese

*Utilitare > Listă de procese* afișează procesele care rulează.

![Fereastra Listă de procese: opt procese cu utilizatorul, starea, cota de CPU, memoria și comanda lor](shots/process-list.svg)

| Tastă | Ce face |
|---|---|
| Tastare, `F4` | Filtrează lista la procesele a căror comandă, nume, utilizator sau număr conține textul; `Esc` îl golește |
| `Ctrl+T` | Afișează procesele ca arbore de părinți și copii |
| `Ctrl+H` | Afișează doar procesele dumneavoastră |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | Sortează după număr, utilizator, stare, încărcare CPU, memorie, comandă |
| `Left`, `Right` | Derulează comenzile lungi |
| `F3` | Afișează detaliile unui proces |
| `F7` | Trimite un semnal pe care îl alegeți |
| `F8`, `Del` | Încheie procesul, după confirmare |
| `Ctrl+R` | Citește lista din nou |

Un clic pe titlul unei coloane sortează după ea. Când un semnal este refuzat din lipsă de permisiune, vi se oferă
posibilitatea de a-l trimite ca root.

## Servicii

*Utilitare > Servicii* listează serviciile sistemului și le controlează, prin systemd, OpenRC, runit sau SysVinit.

![Fereastra Servicii: șapte unități cu starea lor și dacă pornesc la boot](shots/services.svg)

| Tastă | Ce face |
|---|---|
| `Enter` | Afișează detaliile unui serviciu |
| `F3` | Afișează jurnalul lui și îl urmărește |
| `F4` | Editează configurația lui |
| `F5`, `F6`, `F7` | Pornire, repornire, reîncărcare |
| `F8`, `Del` | Oprire, după confirmare |
| `Ctrl+E`, `Ctrl+D` | Activează și dezactivează pornirea la boot |
| `Ctrl+U` | Afișează serviciile dumneavoastră proprii |
| `Ctrl+A` | Afișează unitățile de toate tipurile |
| `Ctrl+S` | Filtrează lista |
| `Ctrl+R` | Citește lista din nou |

Modificarea unui serviciu de sistem necesită de obicei root, ceea ce vi se oferă.

## Monitor de sistem

*Utilitare > Monitor de sistem* afișează încărcarea fiecărui procesor, memoria și swap-ul folosite, precum și
temperaturile și turațiile ventilatoarelor raportate de mașină.

![Fereastra Monitor de sistem: o bară pentru fiecare procesor, memoria și swap-ul, și două temperaturi](shots/system-monitor.svg)

## Editarea mediului

*Utilitare > Editare mediu* afișează variabilele de mediu primite de programele pornite din Navigator și vă permite
să le modificați.

![Editorul de variabile de mediu: variabilele într-o listă și valoarea celei de sub cursor](shots/environment.svg)

- *Variabile* listează numele. Valoarea celei de sub cursor se află pe linia *Valoare*, unde o puteți edita.
- *Redenumire* dă variabilei alt nume.
- *Adăugare* adaugă o variabilă nouă.
- *Ștergere* elimină variabila de sub cursor.
- *OK* păstrează modificările; *Anulare* renunță la toate.

Modificările ajung la programele pe care Navigator le pornește de atunci înainte: vizualizatorul și editorul
externe, comenzile meniului utilizatorului și shell-ul din consolă. Ele durează până când ieșiți din Navigator.

## Informații despre sistem

*Utilitare > Informații sistem* arată ce este mașina: *Placa de bază* și procesorul, *Unități de disc*,
*Memorie*, iar la *Altele* sistemul, nucleul lui, numele gazdei și de cât timp funcționează.

![Caseta Informații sistem: placa de bază, discurile, memoria și sistemul](shots/system-information.svg)

## Calendar

*Utilitare > Calendar* afișează o lună, cu ziua de azi marcată. Sub săptămâni, ziua de sub cursor este scrisă în
întregime în formatul de dată al setărilor [Țară](settings.md#țară).

![Fereastra Calendar afișând ianuarie 2026](shots/calendar.svg)

| Tastă | Ce face |
|---|---|
| Săgeți | Mută de la o zi la alta |
| `PgUp`, `PgDn` | Luna anterioară și cea următoare |
| `Ctrl+PgUp`, `Ctrl+PgDn` | Anul anterior și cel următor |
| `M`, `Y` | Alege o lună sau un an dintr-o listă |
| `T` | Salt la ziua de azi; la fel și butonul *Salt la data curentă* |
| `C` | Comută între celălalt calendar și cel gregorian |
| `Esc` | Închide calendarul |

Meniul *Calendar* are aceleași comenzi și încă două. *Sistem calendaristic* afișează luna într-un alt calendar,
de exemplu cel ebraic, cel islamic sau cel persan. *Vedere calendar* spune ce anume din el se afișează alături de
luna gregoriană: doar luna lui, ziua scrisă în el sub luna gregoriană, luna lui cu ziua gregoriană scrisă sub ea
sau cele două luni una lângă alta.

## Tabel de caractere

`Ctrl+B`, sau *Utilitare > Tabel de caractere*, găsește un caracter și îl tastează acolo unde se află cursorul.

![Caseta Tabel de caractere: blocurile în stânga, caracterele din Basic Latin, și numele și codurile celui ales](shots/character-table.svg)

- *Căutare* găsește caractere după nume, de exemplu `arrow` sau `euro`.
- Lista din stânga alege un grup de caractere, iar linia de sub ea restrânge grupurile după nume.
- Grila din dreapta afișează grupul. Caracterul de sub cursor este descris jos.
- *Inserare* tastează caracterul, iar *Copiere* îl pune în clipboard.

Pe un terminal setat la caractere ASCII simple, tabelul este *Tabel ASCII* din DOS Navigator: 256 de caractere,
cu codul celui de sub cursor în zecimal și în hex.

## SmartPad

`Alt+Q`, sau *SmartPad* din meniul `≡`, deschide un carnet de notițe care se păstrează de la o sesiune la alta. De
fiecare dată când se deschide, adaugă la sfârșit o linie cu data și ora și pune cursorul sub ea, astfel încât
carnetul se citește ca un jurnal. Este o fereastră de [editor](editor.md) și se salvează singură când o închideți.

## Meniul sistem

Meniul `≡`, la capătul din stânga al barei de meniu, conține ce ține de Navigator în ansamblu.

| Element | Ce face |
|---|---|
| *Despre* | Afișează versiunea, licența și autorul |
| *Paletă de comenzi* | Găsește orice [comandă](windows.md#paleta-de-comenzi) după câteva dintre literele ei |
| *Reîmprospătare ecran* | Redesenează tot ecranul, peste ce a lăsat pe el alt program |
| *Odihnă ecran* | Pornește imediat protectorul de ecran |
| *Captură de ecran*, `Shift+Alt+Ins` | Copiază un dreptunghi al ecranului în clipboard |
| *Ecranul utilizatorului*, `Alt+F5` | Afișează [consola](console.md#consola) până la apăsarea unei taste |
| *Fereastră de ieșire*, `Ctrl+O` | Pune deoparte ferestrele pentru a tasta în consolă și le readuce |
| *SmartPad*, `Alt+Q` | Deschide [carnetul de notițe](#smartpad) |
| *Coș pornit/oprit* | Afișează sau ascunde coșul de gunoi pe care sunt lăsate fișierele pentru a fi șterse |
| *Jocuri > Tetris și Pentix*, `Alt+F9` | Deschide [jocul](game.md) |

`Alt+X` iese din Navigator. Întreabă mai întâi; *Nu mai întreba* din întrebare, sau *Confirmare ieșire* de pe pagina
[Confirmări](settings.md#confirmări), dezactivează întrebarea.
