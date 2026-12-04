# Operații cu fișiere

Copierea, mutarea, legăturile, împărțirea și codificarea lucrează asupra selecției: fișierele marcate din panoul
activ sau, când nu e marcat nimic, fișierul de sub cursor. Cele mai multe propun directorul celuilalt panou ca loc
pentru rezultat.

## Copiere și mutare

`F5` copiază selecția, iar `F6` o redenumește sau o mută. Amândouă deschid aceeași casetă de dialog: o linie care
spune unde, modurile de copiere și patru opțiuni.

![Caseta Copiere: unde se copiază, ce se face cu fișierele deja existente și patru opțiuni](shots/copy.svg)

### Unde

Ce tastați pe linie hotărăște ce se întâmplă:

| Tastați | Ce înseamnă |
|---|---|
| Un director care există sau un nume terminat cu `/` | Fișierele ajung în acel director |
| Un nume cu `*` sau `?` | Fiecare fișier este redenumit după acea mască, acolo unde ajunge |
| Orice alt nume, cu un singur fișier selectat | Noul nume al fișierului |
| Orice alt nume, cu mai multe fișiere selectate | Un director care se creează și în care se copiază |

O mască se aplică separat numelui și extensiei: `*.bak` dă fiecărui fișier extensia `bak`. O mască fără punct
acoperă tot numele, așa că `*` păstrează fiecare nume așa cum este.

`F10` sau butonul *Arbore* alege directorul dintr-un arbore. `Down` pe linie deschide istoricul locurilor în care ați
copiat înainte.

### Ce se face cu fișierele care există deja

| Mod | Ce face |
|---|---|
| *Suprascriere toate fișierele existente* | Le înlocuiește fără să întrebe |
| *Adăugare la toate fișierele existente* | Adaugă fiecare fișier la sfârșitul celui deja existent |
| *Întrebare la suprascriere* | Întreabă pentru fiecare. Răspunsul poate fi aplicat tuturor celorlalte |
| *Omitere toate existente* | Le lasă neatinse și le copiază pe celelalte |
| *Actualizare fișiere vechi* | Înlocuiește un fișier doar când cel copiat este mai nou |

Când întreabă, butonul *Redenumire* vă permite să dați copiei alt nume.

### Opțiuni

- *Verificare spațiu liber* se oprește înainte de copiere când destinația nu are destul loc.
- *Păstrare atribute* păstrează pe copii permisiunile, proprietarul și momentele de timp. Ce nu a putut fi păstrat
  este raportat; copierea în sine reușește totuși.
- *Urmărire legături* copiază ceea ce indică o legătură, nu legătura însăși.
- *Ștergere surse* șterge originalele după ce au fost copiate, ceea ce face din copiere o mutare.

Modul și opțiunile sunt reținute până când ieșiți din Navigator.

### În timpul copierii

Caseta de progres arată viteza și timpul rămas. *Fundal* trimite copierea deoparte, ca să puteți lucra în continuare:
pe bara de meniu apare un procent, iar un clic pe el aduce caseta înapoi. Dacă în acest timp copierea are o
întrebare, procentul arată un `?` și vă așteaptă. *Oprire* întreabă înainte de a abandona copierea.

Fișierele copiate își pierd marcajul; cele omise și-l păstrează.

`Ctrl+Z` anulează copierea; vedeți [Anulare](#anulare).

## Creare director

`F7` creează un director în panoul activ. Tastați o cale precum `a/b/c` pentru a crea toate directoarele de pe drum,
sau mai multe nume separate prin `;` pentru a crea mai multe.

![Caseta Creare director, cu o linie pentru nume](shots/make-directory.svg)

## Redenumire rapidă

`Shift+F6` sau *Fișier > Unelte de redenumire > Redenumire rapidă* cere, într-o casetă mică, noul nume al fișierului
de sub cursor. Redenumește un singur fișier pe loc; pentru a muta un fișier sau a redenumi mai multe după o mască,
folosiți `F6`.

## Redenumire multiplă

`Alt+A` sau *Fișier > Unelte de redenumire > Redenumire multiplă* redenumește fișierele marcate după un singur model.
Lista din jumătatea de jos arată fiecare nume nou înainte să se facă ceva, iar linia de sub ea spune ce nu e în
regulă când un nume nu poate fi folosit: un nume gol, un nume care conține `/`, două fișiere cu același nume sau un
nume deja ocupat.

![Caseta Redenumire multiplă: măștile, căutarea și înlocuirea, opțiunile, contorul și lista numelor vechi și noi](shots/multi-rename.svg)

Un nume nou se formează în trei pași.

**Măștile.** *Mască nume* construiește numele, iar *Mască extensie* extensia. Textul este luat așa cum este, iar un
substituent între paranteze drepte este înlocuit:

| Substituent | Înseamnă |
|---|---|
| `[N]` | Numele vechi fără extensie |
| `[N3]` | Al treilea caracter al lui |
| `[N2-5]` | Caracterele lui de la al doilea la al cincilea |
| `[N2-]` | De la al doilea caracter încolo |
| `[N2,4]` | Patru caractere începând cu al doilea |
| `[N-3-]` | Ultimele trei caractere |
| `[E]` | Extensia veche, tăiată în aceleași moduri |
| `[P]` | Numele directorului în care se află fișierul, tăiat în aceleași moduri |
| `[C]` | Un contor, după *Contor*, *Pas* și *Cifre* |
| `[C10+5:3]` | Un contor care pornește de la 10, crește cu 5 și are trei cifre: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | Data și ora modificării fișierului |
| `[[]` `[]]` | Un `[` și un `]` |

O mască de extensie goală lasă numele fără punct.

**Căutare și înlocuire.** *Caută* și *Înlocuiește cu* lucrează asupra întregului nume format de măști.

- *Expresie regulată* tratează căutarea ca expresie regulată; înlocuirea poate folosi atunci `\1` pentru un grup.
- *Majuscule/minuscule* deosebește literele mari de cele mici.
- *Doar prima potrivire* înlocuiește o singură potrivire în fiecare nume, nu pe toate.

**Majuscule.** *Neschimbat*, *minuscule*, *MAJUSCULE*, *Cuvinte cu Inițială* sau *Doar prima*.

*Curățare nume* repară numele înaintea celor trei pași: octeții care nu sunt UTF-8 sunt citiți în *Pagină de cod*
aleasă, caracterele de control devin `_`, iar numele dintr-un director care diferă doar prin majuscule sunt
numerotate.

Un fișier al cărui nume iese la fel este lăsat neatins. Numele care se schimbă între ele, `a` în `b` și `b` în `a`,
sunt redenumite corect.

### Nume care trebuie curățate

*Fișier > Unelte de redenumire > Selectare nume greșite* marchează în panou fiecare fișier al cărui nume ar fi
schimbat de *Curățare nume*: un nume care nu este UTF-8 valid, unul scris într-o formă Unicode descompusă, unul care
conține un caracter de control și numele care diferă de altul doar prin majuscule. `Alt+A` cu *Curățare nume* bifată
le redenumește apoi.

## Ștergere

`F8`, sau `Del` cu linia de comandă goală, șterge selecția după ce întreabă. `Shift+F8`, `Shift+Del` sau *Fișier >
Ștergere un singur fișier* șterge fișierul de sub cursor, oricare ar fi fișierele marcate.

![Caseta Ștergere întrebând dacă se șterge un fișier, cu opțiunea Ștergere recursivă](shots/erase.svg)

- *Ștergere recursivă* șterge directoarele cu tot ce conțin, fără să întrebe pentru fiecare.
- *Mutare la coș* apare când [Coșul](drives.md#coșul) este folosit. Debifată, fișierele sunt șterse
  definitiv.

Fără *Ștergere recursivă* sunteți întrebat despre un director care nu este gol și despre fișierele în care nu puteți
scrie; fiecare întrebare poate primi un răspuns valabil pentru toate celelalte. Ce întrebări se pun se stabilește
pe pagina [Confirmări](settings.md#confirmări) a setărilor.

O ștergere lungă poate fi trimisă în fundal, la fel ca o copiere.

## Anulare

`Ctrl+Z` sau *Fișier > Anulare operație cu fișiere* anulează ultima operație cu fișiere, iar o nouă apăsare pe cea
dinaintea ei, până la cincizeci. Spune ce urmează să facă și întreabă mai întâi.

| Operație | Ce face anularea |
|---|---|
| O copiere, `F5` sau o lipire | Elimină ce a creat copierea, dar doar fișierele neschimbate de atunci: în Coș pe disc, definitiv în alte locuri |
| O mutare, `F6` sau o tăiere și lipire | Mută fișierele înapoi |
| O redenumire, `F6`, `Alt+F6`, `Shift+F6` sau `Alt+A` | Readuce numele vechi |
| Ștergerea în [Coș](drives.md#coșul) | Restaurează fișierele din Coș |
| Directorul nou creat cu `F7` | Îl elimină, dacă este încă gol |

Un fișier înlocuit de o copiere sau o mutare este pierdut definitiv, iar întrebarea spune câte au fost. Ștergerea
definitivă, atributele și legăturile nu pot fi anulate, nici copierea sau mutarea într-o arhivă ori dintr-o arhivă.
Lista operațiilor durează până la închiderea lui Navigator și este comună tuturor ferestrelor managerului de
fișiere. Cât timp linia de comandă conține text, `Ctrl+Z` îi rămâne liniei de comandă.

## Atributele fișierelor

`Alt+E` schimbă atributele selecției. Se aplică doar ce schimbați, așa că fișierele care diferă în alte privințe își
păstrează diferențele. *Recursiv* aplică schimbarea și la tot ce se află în directoare.

![Caseta Atribute fișier pe pagina Mod: biții de permisiuni, modul octal, utilizatorul, grupul și data](shots/file-attributes.svg)

- *Mod* conține permisiunile: o grilă de citire, scriere și execuție pentru proprietar, grup și ceilalți, același
  lucru ca număr octal, proprietarul și grupul, precum și data și ora. În grilă, `R`, `W` și `X` bifează un rând
  întreg.
- *ACL* listează intrările de control al accesului de dincolo de mod și le adaugă, le editează și le elimină.
- *Xattrs* listează atributele extinse.
- *Indicatori* conține indicatorii sistemului de fișiere, cum ar fi imutabil și doar-adăugare.

O casetă care arată `?` înseamnă că fișierele diferă acolo; lăsați-o neatinsă pentru a păstra fiecare fișier așa cum
este.

### Intrări ACL

*Adăugare* și *Editare* pe pagina *ACL* deschid o intrare. *Tip* spune dacă numește un utilizator sau un grup,
*Nume* alege care anume, iar *Permisiuni* sunt *Citire*, *Scriere* și *Execuție*. *Implicit, pentru fișiere noi* o
face intrare implicită a unui director: ce se creează în director o moștenește.

### Atribute extinse

*Adăugare* și *Editare* pe pagina *Xattrs* deschid un atribut, cu *Nume* și *Valoare*. O valoare este text, sau
`0x` urmat de cifre hexazecimale, sau `0s` urmat de base64. Ghilimelele în jurul unei valori o păstrează text.

## Legături

`Shift+F5` creează legături către selecție în directorul pe care îl indicați.

![Caseta Creare legătură: unde ajunge legătura, simbolică sau fizică, și opțiunea Legătură relativă](shots/links.svg)

- *Legătură simbolică* creează un fișier mic care conține calea originalului. Poate indica un director și un alt
  disc.
- *Legătură fizică* dă unui fișier un al doilea nume. Funcționează doar pentru fișiere și doar pe același sistem de
  fișiere.
- *Legătură relativă* scrie calea relativ la legătură, astfel încât legătura și originalul pot fi mutate împreună.
  Se aplică doar legăturilor simbolice.

*Fișier > Legături* are mai mult: editarea locului spre care indică o legătură, transformarea legăturilor în
relative sau absolute, marcarea legăturilor rupte și afișarea tuturor numelor pe care le are un fișier cu legături
fizice.

### Schimbarea țintei legăturilor

*Fișier > Legături > Editare țintă legătură* schimbă legăturile simbolice selectate.

- Cu o singură legătură selectată, o linie conține ținta ei, ca s-o editați. *Legătură relativă* scrie noua țintă
  relativ la legătură.
- Cu mai multe, *Caută* și *Înlocuiește cu* schimbă aceeași parte din fiecare țintă, de care are nevoie un arbore
  care a fost mutat.

*Transformare în relativă* și *Transformare în absolută* rescriu ținta fiecărei legături selectate în celălalt fel,
ajungând la același fișier. *Selectare legături rupte* marchează în panou fiecare legătură care nu indică nimic:
cele marcate cu `!` în listă când aceasta nu arată pictograme.

### Toate numele unui fișier

Un fișier cu legături fizice are mai multe nume, poate în directoare diferite. *Fișier > Legături > Afișare legături
fixe* găsește fiecare nume pe care îl are fișierul de sub cursor pe sistemul lui de fișiere și le listează în panou,
așa cum [Căutare fișier](panels.md#căutare-fișier) listează ce a găsit; `Enter` pe `..` revine. Directoarele pe care nu
aveți voie să le citiți sunt sărite, așa că se pot găsi mai puține nume decât are fișierul. Coloana *Legături* din
vederea detaliată arată câte nume are un fișier.

## Împărțire și combinare

*Fișier > Împărțire/combinare* lucrează asupra fișierului de sub cursor, iar numele fișierului hotărăște care dintre
cele două operații o face.

### Împărțirea

Orice fișier obișnuit este împărțit în părți numite `NAME.001`, `NAME.002` și așa mai departe, în directorul pe
care îl indicați.

![Caseta Împărțire fișier: unde ajung părțile, mărimea unei părți și opțiunea fișierului de sumă de control](shots/split.svg)

- *Mărime parte* este mărimea fiecărei părți: un număr de octeți, sau un număr urmat de `K`, `M` sau `G`, cum ar fi
  `100M` sau `1.44M`.
- *Scriere fișier sumă de control (.crc)* scrie și `NAME.crc`, care conține numele, mărimea și suma de control a
  fișierului. Cu el, fișierul combinat poate fi verificat.

Un fișier nu mai mare decât o parte nu este împărțit. Total Commander, Double Commander și 7-Zip pot combina aceste
părți.

### Combinarea

Pe o parte (`NAME.001`) sau pe `NAME.crc` al unui set, comanda reface fișierul în directorul pe care îl indicați.
Citește părțile în ordine până când lipsește una. Cu un fișier `.crc` verifică și rezultatul; dacă suma de control
nu se potrivește, fișierul este păstrat și sunteți anunțat.

## Codare și decodare UU

Codarea UU transformă orice fișier în text simplu, care poate fi trimis acolo unde este permis doar text.

### Codarea

`Ctrl+F7` codează fișierul de sub cursor în `NAME.uue`. Un fișier mare este scris în secțiuni, câte un fișier
fiecare.

![Caseta Codare UU: fișierul de scris, prefixele, nivelul de control, liniile pe secțiune și terminațiile de linie](shots/uu-encode.svg)

- *Prefixe* adaugă linii înaintea datelor: data și ora fișierului, tabelul de caractere folosit și statistici.
- *Nivel de control* adaugă sume de control, astfel încât deteriorările să poată fi găsite la decodare: niciuna, pe
  întregul fișier, pe fiecare secțiune, pe fiecare linie sau cea pe 64 de biți.
- *Linii pe secțiune* este numărul de linii de date dintr-o secțiune.
- *Format țintă* alege cum se termină liniile: ca în DOS sau ca în UNIX.

### Decodarea

`Ctrl+F8` decodează fișierul de sub cursor în directorul pe care îl indicați. Un fișier poate conține mai multe
fișiere codate și secțiunile lor în orice ordine.

- *Verificare fișiere existente* întreabă înainte de a înlocui un fișier care există deja.
- *Afișare erori* arată fiecare eroare găsită în date.
- *Păstrare fișiere corupte* scrie un fișier chiar și atunci când datele lui au fost deteriorate.

## Sume de control

O listă de sume de control conține un rezumat al fiecărui fișier, astfel încât fișierele să poată fi verificate mai
târziu pentru deteriorări sau modificări.

![Caseta Calculare sume de control: cinci algoritmi, o listă sau câte o listă pe fișier și numele listei](shots/checksums.svg)

*Fișier > Codificare > Sume de control > Calculare* calculează sumele fișierelor marcate și a tot ce se află într-un
director marcat.

- *Algoritm* este *MD5*, *SHA-1*, *SHA-256*, *SHA-512* sau *BLAKE2b*.
- *O listă pentru toate fișierele* scrie o singură listă, cu numele dat pe linia *Listă*. *Fiecare fișier propria
  listă* scrie o listă lângă fiecare fișier.

*Verificare* citește listele marcate, sau lista de sub cursor, calculează din nou sumele fișierelor pe care le numesc
și raportează câte s-au potrivit. Fișierele care nu s-au potrivit sau lipsesc sunt listate la *Probleme*.

Listele sunt cele pe care le scriu și le verifică `md5sum`, `sha256sum` și rudele lor, așa că fiecare parte le poate
verifica pe ale celeilalte. Algoritmul unei liste se deduce din numele ei, cum ar fi `.sha256sum`, `.sha256` sau
`SHA256SUMS`, iar altfel din lungimea rezumatelor ei.

## Criptare

*Fișier > Codificare > Criptare* criptează și decriptează fișiere cu GnuPG (`gpg`) sau `age`. Un program care nu
este instalat apare estompat.

![Caseta Criptare fișiere: programul, o frază de acces sau cheile destinatarilor și două opțiuni](shots/encryption.svg)

*Criptare* lucrează asupra fișierelor marcate și a tot ce se află într-un director marcat. Fiecare fișier este scris
lângă el însuși ca `NAME.gpg` sau `NAME.age`.

- *Program* este *GnuPG (gpg)* sau *age*.
- *Criptare pentru* o *Frază de acces*, tastată de două ori, sau pentru *Chei ale destinatarilor*. Destinatarii
  sunt separați prin spații: ID-uri de chei sau amprente pentru gpg, chei sau fișiere de chei pentru age. *Chei*
  alege dintre cheile lui gpg.
- *ASCII armor* scrie fișierele criptate ca text; gpg le numește `NAME.asc`.
- *Ștergere originale* elimină fiecare fișier după ce copia lui criptată a fost scrisă.

*Decriptare* lucrează asupra fișierelor criptate marcate, sau a celui de sub cursor, și scrie fiecare înapoi lângă el
însuși, sub numele lui fără terminație. O frază de acces este cerută doar când un fișier are nevoie de ea, și o
singură dată pentru toate.

## Conversie text

*Fișier > Codificare > Conversie text* rescrie fișierele text marcate, sau pe cel de sub cursor, în altă codificare
sau cu alte terminații de linie. Fiecare fișier este modificat pe loc.

![Caseta Conversie fișiere text: codificarea în care se scrie, cum se citesc celelalte fișiere și terminațiile de linie](shots/convert-text.svg)

- *Codificare* este codificarea în care sunt scrise fișierele.
- *Citire non-UTF-8 ca* este codificarea presupusă pentru un fișier care nu este UTF-8 și nu are marcaj de ordine a
  octeților. Dacă nu se alege niciuna, un astfel de fișier este lăsat neatins.
- *Sfârșit linie*: *Păstrare pe linie*, *LF (Unix)*, *CRLF (DOS, Windows)* sau *CR (Mac clasic)*.
- *Păstrare momente* dă fiecărui fișier rescris momentul pe care îl avea.

Un fișier care pare binar, unul al cărui text nu poate fi scris în codificarea aleasă și un fișier foarte mare sunt
lăsate neatinse și vi se spune de ce. Un fișier care ar ieși neschimbat nu este scris.

## Deschidere cu

*Fișier > Deschidere cu* deschide fișierul de sub cursor într-una dintre aplicațiile desktopului, aleasă dintr-o
listă a celor care îi tratează tipul, cea obișnuită fiind prima.

- *Alte aplicații* listează toate celelalte aplicații instalate.
- *Setare implicit* alege aplicația în care se va deschide tipul de acum înainte și nu deschide nimic.
- *Comandă* cere o linie de comandă proprie. `!.!` din ea ține locul fișierului; fără el, numele fișierului este pus
  la sfârșit. Comanda rulează în consolă, iar fiecare extensie își păstrează un istoric al comenzilor folosite.

Are nevoie de `gio` al desktopului sau de uneltele KDE; vedeți *Integrare cu desktopul* pe pagina
[Comunicații](settings.md#comunicații) a setărilor. Un fișier de pe un server este adus mai întâi. Ce schimbă o
aplicație nu este trimis înapoi; ce schimbă o *Comandă* este trimis, după ce comanda se termină.

`Enter` pe un fișier pe care nu îl preia nicio intrare din `extensions.ini` îl deschide și el în aplicația
desktopului, cât timp opțiunea *Alte fișiere la desktop* este bifată pe pagina [Panouri de
fișiere](settings.md#panouri-de-fișiere).

## Imprimare

`Ctrl+F9` sau *Fișier > Imprimare* imprimă fișierele selectate după ce întreabă. Ele ajung la imprimanta sistemului
prin `lp`, sau prin `lpr` acolo unde nu există `lp`, care imprimă pe `$PRINTER` sau pe imprimanta implicită.
Directoarele sunt sărite, iar fiecare fișier este demarcat după ce a ajuns la imprimantă. Editorul își imprimă textul
cu `F8`.
