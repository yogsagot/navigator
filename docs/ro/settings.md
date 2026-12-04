# Setări

*Opțiuni > Setări* cuprinde toate setările, pe cincisprezece pagini. `Ctrl+PgUp` și `Ctrl+PgDn` schimbă pagina;
elementele din *Opțiuni > Configurare* și *Opțiuni > Manager de fișiere* deschid caseta direct la pagina lor.
Dacă țineți mouse-ul nemișcat deasupra unei opțiuni, se afișează ce face aceasta.

*OK* aplică imediat modificările și le scrie în `navigator.ini`. *Anulare* renunță la ele.

![Caseta Setări la pagina Confirmări, cu filele paginilor de-a lungul marginii de sus](shots/settings.svg)

## Sistem

![Caseta Setări la pagina Sistem: opțiunile, directorul temporar, ce se face la un eșec neașteptat, raportul de blocare și accesul root](shots/settings-system.svg)

- *Editor intern* și *Vizualizator intern*: `F4` și `F3` folosesc editorul și vizualizatorul propriu ale lui
  Navigator. Dezactivate, ele rulează programul indicat în `$EDITOR`, respectiv `$PAGER`.
- *Clipboardul sistemului*: copierea în clipboardul desktopului și lipirea din el. Dezactivată, Navigator își ține
  un clipboard propriu.
- *Fișiere ascunse*: un panou nou afișează fișierele ascunse. `Ctrl+H` comută acest lucru pentru un singur panou.
- *Sync după copiere*: fiecare fișier copiat este scris efectiv pe disc înainte de a fi considerat gata.
- *Terminal intern*: `Ctrl+O` afișează consola în interiorul lui Navigator. Dezactivat, întregul terminal este
  predat shell-ului.
- *Ferestre de comandă mărite* și *Ferestre de comandă modale*: cum se deschide o comandă rulată într-o fereastră
  proprie.
- *Director temporar*: unde ajung fișierele temporare. Gol înseamnă `$TMPDIR`.
- *Eșecuri neașteptate*: o eroare neașteptată fie afișează un mesaj cu detaliile ei, fie închide Navigator și
  tipărește detaliile.
- *Raport de blocare după*: câte secunde poate Navigator să nu mai răspundă înainte ca motivul să fie scris în
  `errors.log`.
- *Acces root*: cum poate fi refăcut ca root un pas căruia i s-a refuzat permisiunea: prin `sudo`, prin `pkexec`
  sau niciodată.
- *Root deschis în repaus*: câte minute rămâne deschis accesul root după ultima folosire. Vedeți
  [Lucrul ca root](as-root.md).

## Pornire

![Caseta Setări la pagina Pornire: opțiunile de pornire și de închidere](shots/settings-startup.svg)

- *Rulare automată Meniu utilizator*: meniul utilizatorului (`F2`) se deschide la pornirea lui Navigator.
- *Golire istoric*: intrările de istoric care nu sunt fixate sunt eliminate la fiecare pornire.
- *Ieșire după o oră de inactivitate*: Navigator se închide după o oră fără nicio tastă sau clic.
- *Salvare automată desktop*: ferestrele sunt salvate la ieșire și refăcute la următoarea pornire.
- *Păstrare director*: panoul activ își păstrează directorul după o comandă și într-un desktop restaurat.

## Interfață

![Caseta Setări la pagina Interfață: opțiunile ecranului, mărimea istoricului și întârzierea indiciilor, plus limba, culorile, glifele, marcajele, direcția, filele și lista ferestrelor](shots/settings-interface.svg)

- *Ceas*, *Ascundere bară de meniu*, *Ascundere linie de taste*: ceasul de pe bara de meniu, bara de meniu însăși
  până la `F10` și bara de taste de pe ultimul rând.
- *ESC pentru ecranul utilizatorului*: `Esc` pe o linie de comandă goală afișează consola până la următoarea tastă.
- *Ascundere linie de comandă* și *Ascundere automată linie de comandă*: linia de comandă este ascunsă mereu, sau
  cât timp este goală.
- *Cursor bloc la inserare*: un cursor de tip bloc pe linia de comandă.
- *Poziția în editor* și *Poziția în vizualizator*: un fișier se redeschide în fereastra și la locul unde a fost
  lăsat.
- *Istoric editare*, *Istoric vizualizare*, *Istoric directoare*: se păstrează listele pe care le afișează
  `Alt+PgUp`, `Alt+PgDn` și `Alt+Backspace`.
- *Mărime istoric*: câte intrări păstrează fiecare listă de istoric.
- *Indiciu după (ms)*: cât timp trebuie să stea mouse-ul nemișcat până apare un indiciu; 0 pentru niciunul.
- *Limbă*: limba titlurilor și a mesajelor.
- *Culori*: câte culori se trimit terminalului.
- *Glife*: ce caractere se presupune că are fontul terminalului: ASCII simplu, Unicode sau pictogramele unui Nerd
  Font.
- *Estompare sub dialoguri*: ceea ce se află în spatele unei casete de dialog este desenat estompat.
- *Marcaje*: cum sunt desenate casetele de bifare și butoanele radio.
- *Direcție text*: de la stânga la dreapta, de la dreapta la stânga sau după cum se citește limba.
- *File de setări*: unde își afișează această casetă filele.
- *Listă ferestre*: dacă ferestrele deschise sunt enumerate pe bara de meniu, după număr sau cu titlurile lor.

## Confirmări

Fiecare casetă de bifare face ca Navigator să întrebe înainte de acțiune: ștergerea unui fișier, ștergerea mai
multora, ștergerea unui director care nu este gol, ștergerea fișierelor doar-citire, crearea unui director pe care
îl numește o copiere, o tragere și plasare, ieșirea, salvarea în editor, ștergerea unui marcaj și închiderea unei
ferestre de comandă a cărei comandă încă rulează.

## Protecții

![Caseta Setări la pagina Protecții: protecțiile de ecran selectate și cele disponibile, și timpul până pornește una](shots/settings-savers.svg)

O protecție de ecran preia ecranul după un timp fără nicio tastă sau clic.

- Protecțiile din lista *Selectate* se alternează. *Adăugare* mută una din lista *Disponibile*, iar *Eliminare*
  o scoate.
- *Oră* este cât timp se așteaptă, sau *Niciodată*.
- *Apelare cu mouse-ul*: mutarea indicatorului în colțul din dreapta sus pornește imediat o protecție; cât timp
  stă în colțul din dreapta jos, nu pornește niciuna.

## Țară

![Caseta Setări la pagina Țară: formatul datei, ora, prima zi a săptămânii, calendarul și un exemplu](shots/settings-country.svg)

- *Format dată*: ordinea în care sunt scrise datele, sau *Personalizat*, cu formatul scris pe linia *Format
  propriu*.
- *Oră*: ceas de 12 sau de 24 de ore.
- *Prima zi*: prima zi a săptămânii în calendare.
- *Sistem calendaristic* și *Vedere calendar*: ce calendar afișează fereastra Calendar și dacă acesta stă alături
  de cel gregorian.

*Exemplu* arată o dată și o oră scrise după cum s-a ales.

## Editor/vizualizator

![Caseta Setări la pagina Editor/vizualizator: opțiunile editorului, ale vizualizatorului, marginile, mărimea tabului, sfârșitul de linie și codificarea de rezervă](shots/settings-editor-viewer.svg)

Cu ce pornește o fereastră nouă de editor sau de vizualizator. Majoritatea opțiunilor editorului pot fi comutate
pentru o singură fereastră din meniul ei *Opțiuni*.

Opțiunile editorului:

- *Copii de rezervă*: salvarea cu `F2` păstrează fișierul vechi ca `NAME.bak`.
- *Backspace deindentează*: `Backspace` în spațiile de la început revine la indentarea unei linii de mai sus.
- *Paranteze automate*: tastarea lui `(`, `{` sau `[` tastează și perechea sa.
- *Indentare automată*: `Enter` indentează linia nouă la fel ca pe cea de deasupra.
- *Încadrare automată* și *Justificare la încadrare*: o linie tastată dincolo de marginea dreaptă este încadrată,
  iar linia rămasă în urmă este lățită până la margine.
- *Blocuri verticale*: blocurile sunt marcate pe coloane.
- *Umplere optimă*: spațiile care ajung până la o poziție de tab sunt scrise ca tab.
- *Evidențiere linie* și *Evidențiere coloană*: linia și coloana cursorului sunt evidențiate.
- *Blocuri persistente*: blocul rămâne marcat când se mută cursorul. *Suprascriere blocuri*, cu aceasta
  dezactivată: tastarea și lipirea înlocuiesc blocul.
- *Blocare fișier*: editorul ține pe fișierul său o blocare pe care o pot vedea alte programe.
- *Tasta Tab inserează tab*: `Tab` inserează un caracter tab, nu spații.
- *Numere de linie*: liniile sunt numerotate în stânga.
- *Server de limbaj*: un editor nou își deschide textul pe [serverul de limbaj](editor.md#servere-de-limbaj) pe
  care `lsp.ini` îl indică pentru el. Dezactivat implicit, deoarece pornește un program.
- *Bandă de opțiuni*: rama de jos afișează opțiunile ferestrei, iar un clic comută una dintre ele.

Opțiunile vizualizatorului: *Mod hex* deschide fișierele în hexazecimal, *Încadrare linii* încadrează liniile
lungi, iar *Bandă de opțiuni* este ca la editor.

- *Marg. stângă*, *Marg. dreaptă*, *Paragraf*: marginile pentru
  [formatarea paragrafelor](editor.md#margini).
- *Mărime tab*: lățimea unui tab.
- *Sfârșit linie (editor)*: sfârșitul de linie pe care îl primește un fișier nou.
- *Codificare de rezervă*: cum citește editorul un fișier care nu este UTF-8.

## Tipuri vizualizare

![Caseta Setări la pagina Tipuri vizualizare: fiecare tip de fișier pe care F3 îl afișează special, cu o casetă care îl comută și măștile sale de fișiere](shots/settings-viewer-types.svg)

Ce fișiere afișează `F3` altfel decât ca text: Markdown, reStructuredText și HTML ca pagină, PDF ca textul său,
imaginile ca imagini, CSV și TSV ca tabel, iar fișierele structurate (JSON, YAML, TOML, XML) ca arbore. Fiecare
are o casetă de bifare care îl activează și o linie de [măști de fișiere](panels.md#măști-de-fișiere) care spune la ce
fișiere se aplică. *Baze de date SQLite* este masca fișierelor care se deschid ca bază de date.

## Panouri de fișiere

![Caseta Setări la pagina Panouri de fișiere: comportamentul panourilor și opțiunile de afișare, butonul drept și memorarea setărilor de director](shots/settings-file-manager.svg)

Comportament:

- *Schimbare automată director*: panoul urmează cursorul din arborele de alături.
- *Tragere din coloane*: fișierele pot fi trase cu mouse-ul afară dintr-un panou.
- *Bip după copiere*: clopoțelul terminalului sună când se termină o copiere.
- *ENTER deschide arhiva*: `Enter` pe o arhivă intră în ea ca într-un director.
- *ENTER montează imagini disc*: `Enter` pe un fișier `.iso` sau `.img` îl montează și îl deschide.
- *SPACE comută selecția*, *DEL șterge fișiere*, *BS - la directorul părinte*: aceste taste acționează asupra
  panoului cât timp linia de comandă este goală.
- *Tastele ←/→*: săgețile, `Home` și `End` editează o linie de comandă care conține text. Dezactivată, fac asta
  împreună cu `Shift`.
- *Reîmprospătare automată*: un panou își citește din nou directorul când acesta se schimbă pe disc.
- *F8 mută la coș*: `F8` mută fișierele în Coș în loc să le șteargă.
- *Alte fișiere la desktop*: `Enter` pe un fișier pentru care nu este stabilit niciun program îl deschide în
  aplicația desktopului.
- *Revenire la poziția cursorului*: la întoarcerea într-un director, cursorul este pus unde a fost lăsat.
- *Lățime coloană Miller*: lățimea unei coloane în vederea Miller.

Afișare:

- *Titluri coloane*: un rând de titluri deasupra coloanelor.
- *Separator info*: o linie deasupra totalurilor de sub listă.
- *Caracter de marcare* și *Semn*: un fișier marcat este însemnat cu un semn, și care anume.
- *Linie țintă legătură*: o linie sub panou arată spre ce indică o legătură simbolică.
- *Indicatori opțiuni*: rama de jos afișează opțiunile panoului, iar un clic comută una dintre ele.
- *Stare git*: într-un arbore de lucru git, starea fiecărui fișier, iar ramura în titlu.

*Butonul drept* alege ce face butonul drept al mouse-ului într-un panou: deschide meniul contextual sau marchează
fișiere. *Memorare setări director* alege care directoare își păstrează propria ordine de sortare, vedere,
coloane și mască de fișiere.

## Panou info

![Caseta Setări la pagina Panou info: liniile pe care le afișează panoul de informații, toate bifate](shots/settings-drive-info.svg)

Ce linii afișează panoul de informații (`Ctrl+L`): numele directorului, totalurile sale, fișierul de sub cursor,
detaliile media, mărimea volumului, spațiul liber și eticheta sa, memoria mașinii și fișierul de informații al
directorului.

## Panouri implicite

![Caseta Setări la pagina Panouri implicite: ordinea de sortare, liniile de sub listă, panoul stâng și modul panoului](shots/settings-panel-defaults.svg)

Cum pornesc panourile unui manager de fișiere nou.

- *Ordine* și *Ordine inversă*: ordinea în care sunt listate fișierele.
- *Lungime director*: mărimea fiecărui director este calculată și afișată.
- *Fișierul curent*, *Fișiere selectate*, *Totaluri*, *Spațiu liber*: liniile de sub listă.
- *Evidențiere fișiere*: fișierele sunt colorate după tipul lor.
- *Executabile întâi* și *Arhive întâi*: aceste fișiere sunt listate înaintea celorlalte.
- *Panoul stâng în noul Manager va fi*: un panou de fișiere, panoul de informații, un arbore sau nimic.
- *Mod panou*: vederea simplă, detaliată sau listă.

## Coloane

![Caseta Setări la pagina Coloane: coloanele pentru disc, pentru o căutare de fișiere și pentru o arhivă](shots/settings-column-defaults.svg)

Ce coloane afișează un panou în vederea detaliată, stabilite separat pentru trei tipuri de listare. `Alt+K` le
schimbă pentru un singur panou; vedeți [Configurare coloane](panels.md#configurare-coloane).

- *Unitate*: un director de pe disc sau de pe un server. Coloanele sunt *Mărime*, *Atribute*, *Legături* (câte
  nume are fișierul), *Proprietar* și *Dată*.
- *Căutare*: lista cu care [Căutare fișier](panels.md#căutare-fișier) umple un panou. Aceleași coloane.
- *Arhive*: în interiorul unei arhive. *Mărime originală*, *Mărime compr.*, *Raport* (cât de mult a fost
  comprimat), *Atribute*, *Proprietar* și *Dată*.

## Evidențiere

![Caseta Setări la pagina Evidențiere: măștile de fișiere ale celor cinci grupuri pe care le colorează panourile](shots/settings-highlight-groups.svg)

[Măștile de fișiere](panels.md#măști-de-fișiere) ale celor cinci grupuri pe care le colorează panourile: *Imagini*,
*Audio și video*, *Documente*, *Cod sursă* și *Fișiere temporare*. Un fișier care se potrivește cu masca unui grup
este listat în culoarea acelui grup cât timp opțiunea *Evidențiere fișiere* este bifată pentru panou. Culorile
însele sunt ale temei și se schimbă din *Opțiuni > Culori* ([Culori](customizing.md#culori)).

Aceste grupuri colorează numele din panouri; ce culori primește textul din interiorul unui fișier în vizualizator
și în editor se stabilește în `highlight.ini` ([Evidențierea sintaxei](editor.md#evidențierea-sintaxei)).

## Comunicații

![Caseta Setări la pagina Comunicații: temporizările conexiunilor, fișierele aduse, integrarea cu desktopul, opțiunile ssh și notificările](shots/settings-remote.svg)

- *Keep-alive la fiecare*: cât de des se trimite un mesaj care ține deschisă o conexiune la un server.
- *Conectarea așteaptă*: cât timp se așteaptă răspunsul unui server.
- *Închidere conexiune inactivă*: cât timp rămâne deschisă o conexiune nefolosită.
- *Modificări la fiecare*: cât de des este verificat directorul unui server pentru modificări.
- *Un fișier adus și modificat se trimite înapoi*: dacă un astfel de fișier este încărcat din nou: după
  întrebare, întotdeauna sau niciodată.
- *Integrare cu desktopul*: serviciile cărui desktop sunt folosite pentru volume, legături și deschiderea
  fișierelor.
- *Opțiuni ssh shell la distanță*: cuvinte adăugate la comanda `ssh` a fiecărui shell la distanță.
- *Notificare când o operație lungă se termină nesupravegheată*: cum este anunțat desktopul că o operație lungă
  s-a terminat în timp ce terminalul era în fundal.

## Unelte

![Caseta Setări la pagina Unelte: fișierele de identitate age și cât de des citesc lista de procese, serviciile și monitorul de sistem](shots/settings-tools.svg)

- *Fișiere de identitate age*: fișierele de chei cu care decriptează `age`.
- *Lista de procese citește la*, *Serviciile citesc la*, *Monitorul de sistem citește la*: cât de des se
  reîmprospătează aceste ferestre.
- *Manager de servicii*: cu ce manager de servicii comunică fereastra Servicii.
- *Jurnal: linii arătate de F3*: cât din jurnalul unui serviciu afișează `F3` la deschidere.
