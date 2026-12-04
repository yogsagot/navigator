# Comparare

## Compararea directoarelor

*Panou > Comparare directoare* compară după nume fișierele celor două panouri.

![Caseta Comparare directoare: ce se compară și ce se face cu fișierele care diferă](shots/compare-directories.svg)

- *Comparare mărime*, *Comparare moment*, *Comparare atribute* și *Comparare conținut* aleg ce face ca două fișiere cu
  același nume să fie considerate la fel. Doar *Comparare conținut* citește fișierele și durează mai mult.
- *Selectare* marchează, în fiecare panou, fișierele care nu au pereche în celălalt. Copierea fișierelor marcate de
  partea cealaltă aduce celălalt director la zi.
- *Deselectare* elimină în schimb marcajul de pe acele fișiere.
- *Fereastră, recursiv* compară directoarele cu tot ce conțin și deschide fereastra Sincronizare.

## Sincronizare

Fereastra Sincronizare listează fiecare fișier care se află doar într-o parte sau diferă, cu directorul panoului din
stânga în stânga. Fiecare rând are o acțiune: copiere spre dreapta, copiere spre stânga, ștergere sau omitere.
Fereastra propune una, iar meniul *Sincronizare* o schimbă pentru rândul de sub cursor sau pentru toate rândurile
deodată.

![Fereastra Sincronizare: trei fișiere care diferă, fiecare cu direcția în care ar fi copiat, și mărimile și datele din ambele părți](shots/synchronize.svg)

- *Sincronizare*, `F5`, execută acțiunile, după ce întreabă.
- *Comparare fișiere*, `Enter` sau `F3`, arată cele două fișiere ale rândului unul lângă altul.
- *Comparare din nou*, `Ctrl+R`, citește din nou ambele directoare.
- *Afișare doar stânga*, *Afișare doar dreapta*, *Afișare diferite* și *Afișare identice* aleg ce rânduri sunt
  listate.
- *Vedere arbore*, `Ctrl+T`, listează rândurile ca arbore de directoare.
- *Opțiuni* stabilește cum se compară fișierele și o [mască de fișiere](panels.md#măști-de-fișiere) pentru fișierele luate
  în seamă.

### Opțiuni

*Opțiuni* din fereastra Sincronizare stabilește ce se compară și cum. *OK* compară din nou ambele directoare.

- *Mască* alege fișierele luate în seamă; goală, compară totul. Modelele sunt separate prin `;`. Un `-` înaintea
  unui model îi lasă fișierele deoparte, iar un `/` după unul numește directoare: `*.py;-.git/`.
- *Momentele sunt aceleași* spune cât de apropiate trebuie să fie două momente: *Exact, la secundă*, *În 2 secunde
  (FAT)* sau *Într-un minut (FTP)*.
- *Sau la exact o oră distanță* consideră la fel și momentele aflate la o oră distanță, ceea ce face trecerea la
  ora de vară sau de iarnă unui disc FAT.
- *Asimetric: dreapta devine o copie a stângii* propune ștergerea a ceea ce are doar partea dreaptă și copierea spre
  dreapta a fiecărui fișier care diferă, oricare ar fi mai nou.

## Compararea fișierelor

*Fișier > Comparare fișiere* arată două fișiere unul lângă altul, cu diferențele marcate. Ia cele două fișiere
marcate din panoul activ. Fără niciunul marcat, ia fișierul de sub cursor și fișierul cu același nume din celălalt
panou sau, când nu există unul cu acest nume, fișierul de sub cursorul celuilalt panou.

![Două versiuni ale unui fișier una lângă alta, cu liniile schimbate și adăugate marcate](shots/compare-files.svg)
