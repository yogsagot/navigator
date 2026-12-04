# Panouri

Managerul de fișiere afișează două panouri alăturate, fiecare cu fișierele unui director. Unul dintre ele este
activ: are bara cursorului, comenzile lucrează cu fișierele lui și de obicei propun directorul celuilalt panou ca
loc pentru rezultat.

![Un panou: întâi directoarele, apoi fișierele cu mărimile lor, și trei rânduri despre fișierul de sub cursor](shots/panel.svg)

## Deplasarea

| Tastă | Ce face |
|---|---|
| `Tab` | Trece în celălalt panou |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Mută cursorul |
| `Enter` | Intră într-un director sau într-o arhivă, rulează un program sau deschide un fișier |
| `Backspace`, `Ctrl+PgUp` | Merge în directorul părinte |
| `Ctrl+\` | Merge în directorul rădăcină |
| `Ctrl+R` | Recitește directorul |
| `Alt+Backspace` | Listează directoarele în care ați fost |
| `Alt+=` | Afișează același director în celălalt panou |
| `Ctrl+U` | Schimbă între ele cele două panouri |

Literele tastate se scriu pe linia de comandă de sub panouri; consultați [linia de comandă](console.md).

Un panou își recitește singur directorul când ceva se schimbă în el.

## Moduri de afișare

`Ctrl+Y` trece prin trei moduri de afișare ale unui panou:

![Un panou în modul detaliat: numele, mărimea, atributele și data fiecărui fișier, pe coloane](shots/panel-detailed.svg)

- *Simplu*: nume și mărimi.
- *Detaliat*: nume cu mărime, atribute, proprietar și dată, pe coloane. `Alt+K` alege coloanele.
- *Listă*: doar nume, pe mai multe coloane.

În modurile simplu și detaliat, `Left` și `Right` derulează numele lungi. În modul detaliat, un clic pe titlul unei
coloane sortează după acea coloană, iar un al doilea clic inversează ordinea.

`Ctrl+H` afișează sau ascunde fișierele ascunse, iar `Alt+I` afișează sau ascunde rândurile de sub listă.

## Sortare

`Alt+B` alege ordinea unui panou: după nume, extensie, mărime, timp, atribute, proprietar sau tip, în oricare
sens, ori fără sortare. Directoarele sunt listate înaintea fișierelor.

## Marcarea fișierelor

Comenzile lucrează cu fișierele marcate sau, când niciunul nu este marcat, cu fișierul de sub cursor.

| Tastă | Ce face |
|---|---|
| `Ins`, sau `Space` cu linia de comandă goală | Marchează sau demarchează fișierul și coboară |
| `Gray +` | Marchează fișierele care se potrivesc cu o mască |
| `Gray -` | Demarchează fișierele care se potrivesc cu o mască |
| `Gray *` | Inversează marcajele |
| `Ctrl+A` | Marchează tot |

Cu mouse-ul, butonul din mijloc marchează un fișier, iar tragerea cu el marchează fiecare fișier peste care
trece. `Shift` sau `Ctrl` împreună cu un clic stânga marchează de la cursor până la fișierul pe care s-a făcut
clic.

Rândurile de sub listă arată câte fișiere sunt marcate și mărimea lor totală.

## Căutare rapidă

`Ctrl+S` pornește o căutare după nume: tastați primele litere și cursorul merge la primul nume care începe cu ele.
Un nou `Ctrl+S` merge la următorul. `Esc` încheie căutarea; orice altă tastă o încheie și face ce face de obicei,
astfel că `Enter` intră direct în directorul găsit.

## Copierea prin clipboard

`Ctrl+C` copiază selecția, iar `Ctrl+X` o decupează; `Ctrl+V` într-un alt director lipește fișierele acolo, cu
aceleași întrebări ca la [Copiere și mutare](file-operations.md#copiere-și-mutare). `Esc` uită fișierele. Aceste taste
lucrează în panou cât timp linia de comandă este goală.

## Cealaltă parte

Partea care nu este activă poate afișa altceva în locul panoului:

| Tastă | Ce afișează |
|---|---|
| `Ctrl+T` | Un arbore de directoare |
| `Ctrl+Q` | O vizualizare rapidă a fișierului de sub cursor |
| `Ctrl+L` | [Informații](#panoul-de-informații) despre director, disc și fișierul de sub cursor |

Aceeași tastă readuce panoul. `Ctrl+F1` și `Ctrl+F2` ascund partea stângă și cea dreaptă, `Ctrl+P` ascunde partea
care nu este activă, iar `Alt+Left` și `Alt+Right` mută separatorul dintre părți.

`Alt+F12` trece la coloanele Miller: un șir de coloane înguste, câte una pentru fiecare director de pe drum, cu o
previzualizare a ceea ce se află sub cursor.

![Coloane Miller: directorul src, directorul navkit din el cu widget.py sub cursor și începutul textului din widget.py](shots/miller.svg)

## Panoul de informații

`Ctrl+L` pune informații despre panoul activ în locul celuilalt panou, iar un nou `Ctrl+L` readuce panoul. Ele
urmăresc panoul activ pe măsură ce vă deplasați:

![Panoul de informații: directorul și totalurile lui, fișierul de sub cursor cu tipul, mărimea, timpii, atributele, proprietarul și legăturile lui, mărimea discului, spațiul liber și eticheta, și memoria](shots/info-panel.svg)

- numele directorului, câte fișiere conține și mărimea lor;
- fișierul de sub cursor: tipul, mărimea, timpii, atributele, proprietarul, numărul de legături și inode-ul. O
  imagine, un sunet, un videoclip, un PDF și un program primesc mai mult: mărimea în pixeli, durata, fluxurile,
  paginile sau bibliotecile de care are nevoie programul. Ce primesc un sunet sau un videoclip necesită `ffprobe`
  din FFmpeg;
- sistemul de fișiere pe care se află directorul: mărimea lui, spațiul liber și dispozitivul sau eticheta. Pe un
  server, serverul și felul în care se face conexiunea; într-o arhivă, arhiva;
- memoria calculatorului, cât mai pot folosi programele și cât ocupă Navigator însuși;
- fișierul de informații al directorului, `DirInfo` sau `File_ID.DIZ`, când există.

Când conținutul nu încape, `Tab` mută tastatura în el, ca să-l derulați cu săgețile, `PgUp` și `PgDn`; rotița
mouse-ului îl derulează și ea. Pagina [Panou info](settings.md#panou-info) a setărilor alege ce rânduri sunt
afișate.

## Mai mulți manageri de fișiere

`Ctrl+F3` deschide o altă fereastră de manager de fișiere. Consultați [Ferestre](windows.md) pentru trecerea de la
o fereastră la alta.

## Măști de fișiere

Mai multe casete de dialog primesc o mască de fișiere. O mască este unul sau mai multe șabloane separate prin `;`,
unde `*` înseamnă orice text, iar `?` orice caracter. Un șablon care începe cu `-` exclude ce se potrivește cu el,
iar ultimul șablon care se potrivește cu un nume decide: `*;-*.bak` înseamnă toate fișierele, mai puțin copiile de
rezervă.

## Opțiunile panoului

`Alt+S`, sau *Panou > Configurare panou*, stabilește cum își listează fișierele panoul activ. Aceleași opțiuni
pentru fiecare panou nou se află pe pagina *Panouri implicite* a [setărilor](settings.md#panouri-implicite).

- *Sortare după* alege ordinea: după nume, extensie, mărime, timp, atribute, proprietar sau tip, ori fără sortare.
  *Ordine inversă* o inversează.
- *Lungime director* calculează mărimea fiecărui director și o afișează.
- *Fișierul curent*, *Fișiere selectate*, *Totaluri* și *Spațiu liber* aleg rândurile afișate sub listă.
- *Evidențiere fișiere* colorează fișierele după tipul lor.
- *Executabile întâi* și *Arhive întâi* listează aceste fișiere înaintea celorlalte.
- *Mască* limitează panoul la fișierele care se potrivesc cu o [mască](#măști-de-fișiere).

## Filtru

`Alt+Del`, sau *Panou > Selecție > Filtru avansat*, alege ce fișiere afișează panoul, după extensiile lor. Caseta
listează `*` și câte o mască pentru fiecare extensie găsită în director.

![Caseta Filtru: câte o mască pentru fiecare extensie din director, două dintre ele marcate](shots/filter.svg)

- `Space` sau `Ins` marchează o mască și trece la următoarea. `+` le marchează pe toate, `-` niciuna, iar `*`
  inversează marcajele.
- *Afișare* face ca panoul să afișeze măștile marcate sau, când niciuna nu este marcată, pe cea de sub cursor.
- *Ascundere* face ca panoul să le omită.
- *Închide* închide caseta. Ea rămâne deschisă după *Afișare* și *Ascundere*, ca să puteți continua să alegeți.

Alegerea lui `*` afișează din nou totul.

## Căutare fișier

`Alt+F7`, sau *Fișier > Căutare*, caută fișiere după nume și după conținut.

![Caseta Căutare fișier: o mască de fișiere, textul de căutat, opțiuni și domeniul](shots/find-file.svg)

- *Mască* stabilește ce nume se caută. Un cuvânt simplu, fără `*` și fără punct, găsește toate numele care încep
  cu el.
- *Text* limitează căutarea la fișierele care conțin textul. Lăsați-l gol pentru a căuta doar după nume.

### Opțiuni

- *Căutare avansată* aplică și limitele stabilite cu butonul *Avansat*.
- *Majuscule/minuscule* deosebește în text literele mari de cele mici.
- *Căutare recursivă* caută și în subdirectoare.
- *Cuvinte întregi* omite textul care face parte dintr-un cuvânt mai lung.
- *Expresie regulată* citește textul ca expresie regulată, potrivită peste mai multe rânduri.

### Domeniu

- *Întregul disc* caută pe tot discul pe care se află panoul.
- *Directorul curent* caută în directorul panoului.
- *Toate unitățile* caută pe toate discurile.

### Rezultatele

Fișierele găsite sunt listate în panou, cu titlul *Căutare:* urmat de mască. Le puteți vizualiza, edita, copia și
șterge acolo ca pe orice alte fișiere; rândul de sub panou spune în ce director se află fiecare. `Enter` pe `..`
revine în directorul din care ați căutat.

### Căutare avansată

Butonul *Avansat* stabilește limite care se aplică atât timp cât *Căutare avansată* este bifată:

- *Dată după* și *Dată înainte* limitează fișierele după momentul modificării. Datele se scriu
  an-lună-zi, de exemplu `2026-01-31`.
- *Mărime peste* și *Mărime sub* le limitează după mărime.
- *Tip* le limitează la executabile, legături simbolice, fișiere ascunse, fișiere doar-citire sau legături rupte.

*Golire* elimină toate limitele.

### Înlocuire în fișiere

`Alt+Shift+F7` deschide aceeași casetă cu încă un rând, *Înlocuiește cu*. Găsește fișierele în același fel și
înlocuiește textul în fiecare dintre ele.

## Crearea unui fișier listă

`Alt+L`, sau *Panou > Creare fișier listă*, scrie numele fișierelor marcate într-un fișier text.

![Caseta Creare fișier listă: numele listei, o acțiune pentru fiecare fișier și două opțiuni](shots/make-list.svg)

- *Nume* este fișierul de scris. Dacă există deja, sunteți întrebat dacă să-l înlocuiți sau să adăugați la
  sfârșitul lui.
- *Acțiune*, când este completată, transformă lista într-un script: un rând pentru fiecare fișier, cu numele
  fișierului pus în textul pe care îl dați. Mai multe rânduri pentru un fișier se separă prin `;`.
- *Căi în fișier* scrie calea întreagă a fiecărui fișier, nu doar numele lui.
- *Determinare automată a căilor* scrie calea doar pentru un fișier care nu se află în directorul fișierului
  listă.

Într-o acțiune, următoarele înlocuiesc părți din numele fiecărui fișier:

| Scrieți | Devine |
|---|---|
| `!` | Numele fără extensie |
| `.!` | Extensia, cu punctul ei |
| `!\` | Directorul fișierului, terminat cu `/` |
| `!/` | Directorul fișierului, fără `/` final |
| `!!` | Un `!` |

O acțiune fără niciunul dintre acestea primește numele fișierului adăugat la sfârșit: `cp` devine `cp nume`.

## Selectare grup

`Gray +` marchează fișierele panoului care se potrivesc cu o [mască de fișiere](#măști-de-fișiere), iar `Gray -` le
demarchează. Ele sunt și *Selectare grup* și *Deselectare grup* în meniul *Panou*.

![Caseta Selectare, cu o mască de fișiere și opțiunea Exceptând masca](shots/select-group.svg)

*Exceptând masca* inversează masca: sunt marcate sau demarcate fișierele cu care nu se potrivește.

## Configurare coloane

`Alt+K`, sau *Panou > Configurare coloane*, alege ce afișează modul detaliat lângă fiecare nume: *Mărime*,
*Atribute*, *Legături*, *Proprietar* și *Dată*.

![Caseta Configurare coloane, cu Mărime și Dată bifate](shots/columns-setup.svg)

- *OK* afișează coloanele bifate.
- *Scurt* afișează doar numele.
- *Complet* afișează toate coloanele, mai puțin *Legături*.

Coloanele cu care pornește un panou nou se află pe pagina [Coloane](settings.md#coloane) a setărilor.

## Găsire duplicate

*Panou > Găsire duplicate* caută sub directorul panoului fișiere cu același conținut și le listează în panou, ca o
căutare.

![Caseta Găsire duplicate: o mască de fișiere pentru imagini, o mărime minimă și Căutare în subdirectoare bifată](shots/find-duplicates.svg)

- *Mască* alege ce fișiere sunt comparate.
- *Mărime minimă* omite fișierele mai mici.
- *Căutare în subdirectoare* caută și în directoarele de dedesubt.

Grupurile care irosesc cel mai mult spațiu vin primele, iar fișierele unui grup rămân împreună, oricum ar fi
sortat panoul. Nimic nu este marcat: marcați copiile pe care nu le doriți și ștergeți-le cu `F8`. Legăturile
simbolice sunt ocolite, iar două nume legate fizic ale aceluiași fișier nu contează ca duplicate.

## Comandă în panou

`Alt+Y`, sau *Panou > Comandă în panou*, rulează o comandă shell în directorul panoului și listează ca listă a
panoului fișierele pe care le afișează aceasta, câte un nume de fișier pe rând. Este pentru comenzi care răspund la
întrebarea „care fișiere?”:

![Caseta Comandă în panou, cu git ls-files --modified tastat](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

O linie de comandă care începe cu `|` face același lucru fără casetă.

## Istoricul directoarelor

`Alt+BkSp`, sau *Panou > Istoric directoare*, listează directoarele prin care au trecut panourile, cel mai recent
primul. *Salt* deschide în panoul activ directorul de sub cursor, iar *Ștergere intrare* îl elimină din listă.

![Caseta Istoric directoare: șapte directoare, cel vizitat ultimul primul, și butoanele Salt, Ștergere intrare și Anulare](shots/directory-history.svg)

## Memorarea unui director

*Panou > Memorare pentru acest director* păstrează ordinea de sortare, modul de afișare și masca de fișiere pe care
le are acum panoul și le folosește ori de câte ori un panou se află în acel director. *Și pentru subdirectoare*
afișează la fel fiecare director de dedesubt, în afară de cel memorat pentru el însuși.

*Listă directoare memorate* afișează directoarele memorate. `Enter` merge la unul, iar `Del` îl uită.
