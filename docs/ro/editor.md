# Editorul

`F4` deschide în editor fișierul de sub cursor. Fiecare comandă se află și în meniul *Editare*, care este pe bara de
meniu cât timp un editor este deschis.

![Editorul pe un fișier Python: textul colorat, iar linia, coloana, terminația de linie și codificarea pe rama de jos](shots/editor.svg)

## Taste

| Tastă | Ce face |
|---|---|
| `F2` | Salvează |
| `Shift+F2` | Salvează sub alt nume |
| `Ctrl+F4` | Închide editorul; întreabă mai întâi dacă textul a fost modificat |
| `Alt+Backspace` | Anulează |
| `Alt+Shift+Backspace` | Refă |
| `Ctrl+Y` | Șterge linia |
| `Ctrl+Backspace` | Șterge cuvântul din stânga |
| `Ctrl+N` | Inserează o linie |
| `F7`, `Ctrl+F7` | [Căutare și înlocuire](#căutare-și-înlocuire) |
| `Alt+G` | [Salt la o linie](#salt-la-o-linie) |
| `Alt+PgUp` | Lista fișierelor editate anterior |

## Deschiderea unui fișier

| Tastă sau element | Ce deschide |
|---|---|
| `F4` | Fișierul de sub cursor |
| `Alt+F4`, `Ctrl+K`, *Fișier > Editare > Editare alternativă* | Fișierul de sub cursor în celălalt editor: vedeți mai jos |
| `Shift+F4`, *Fișier > Editare > Editare fișier nou* | Un fișier pe care îl numiți într-o [casetă de fișier](dialogs.md#alegerea-unui-fișier). Un nume care nu există încă este creat la salvare |
| *Fișier > Editare > Deschidere* | Un fișier pe care îl alegeți într-o casetă de fișier, fără a avea nevoie de managerul de fișiere. Un nume care nu există încă este creat la salvare |
| `Alt+PgUp` | Un fișier din lista fișierelor editate anterior |

`F4` folosește editorul lui Navigator, iar *Editare alternativă* un alt program: cel pe care `editors.ini` îl numește
pentru fișier ([asocieri de fișiere](user-menu.md#asocieri-de-fișiere)), altfel o listă a editoarelor instalate în
terminal, cum ar fi `vim` sau `nano`, cel ales rulând într-o fereastră proprie. Cu opțiunea *Editor intern* debifată
pe pagina [Sistem](settings.md#sistem) a setărilor, cele două taste își schimbă rolurile: `F4` rulează programul din
`editors.ini`, altfel `$EDITOR`, iar *Editare alternativă* folosește editorul lui Navigator. `Ctrl+K` există pentru că
multe administratoare de ferestre închid terminalul la `Alt+F4`.

`F4` pe un director deschide [atributele de fișier](file-operations.md#atributele-fișierelor) ale acestuia.

Un fișier care a fost editat anterior se deschide acolo unde l-ați lăsat.

## Blocuri și clipboardul

Țineți apăsat `Shift` în timp ce mutați cursorul, sau trageți cu mouse-ul, pentru a marca un bloc.

| Tastă | Ce face |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Copiază blocul |
| `Shift+Del`, `Ctrl+X` | Taie blocul |
| `Shift+Ins`, `Ctrl+V` | Lipește |
| `Ctrl+Del` | Șterge blocul |
| `Alt+Shift+I`, `Alt+Shift+O` | Indentează și deindentează blocul |
| `Alt+Shift+U`, `Alt+Shift+L` | Trece blocul în majuscule, în minuscule |
| `Alt+T` | Sortează liniile blocului |
| `Alt+H` | Ascunde sau arată blocul |

[Copiere și lipire](clipboard.md) explică care dintre tastele de copiere și lipire funcționează în care terminal.

Submeniul *Opțiuni* schimbă comportamentul acestei ferestre, cum ar fi indentarea automată, numerele de linie și
evidențierea sintaxei. Cu ce pornește un editor nou se stabilește pe pagina
[Editor/vizualizator](settings.md#editorvizualizator) a setărilor.

## Căutare și înlocuire

`F7` caută text, iar `Ctrl+F7` îl înlocuiește. `Shift+F7` repetă ultima căutare, inclusiv înlocuirea.

Caseta se deschide cu o presupunere despre ce căutați: textul marcat, dacă se află pe o singură linie, altfel
cuvântul de sub cursor.

![Caseta Înlocuire a editorului: textul de căutat, textul nou, opțiunile, direcția, domeniul și originea](shots/editor-replace.svg)

- *Text* este textul căutat. `Down` pe această linie deschide istoricul căutărilor anterioare.
- *Text nou*, la înlocuire, este ceea ce se pune în locul lui.

### Opțiuni

- *Majuscule/minuscule* deosebește literele mari de cele mici.
- *Doar cuvinte întregi* sare peste o potrivire care face parte dintr-un cuvânt mai lung.
- *Întrebare la înlocuire* întreabă înainte de fiecare înlocuire: *Da*, *Nu*, *Toate* pentru aceasta și toate cele
  următoare, sau *Anulare*.

### Unde se caută

- *Direcție*: *Înainte* spre sfârșitul textului, sau *Înapoi* spre începutul lui.
- *Domeniu*: *Global* caută în tot textul, *Text selectat* doar în blocul marcat.
- *Origine*: *Tot domeniul* începe de la începutul domeniului, *De la cursor* de la cursor.

### Înlocuirea

*OK* înlocuiește prima potrivire. *Înlocuire toate* le înlocuiește pe toate și spune câte au fost înlocuite. Fiecare
înlocuire poate fi anulată separat.

### Bara de căutare

`Ctrl+F` și `Ctrl+R` deschid o bară în interiorul ferestrei editorului în locul unei casete. Caută pe măsură ce
tastați, luminează fiecare potrivire de pe ecran și poate căuta după expresii regulate.

## Salt la o linie

![Caseta Salt la linie cu 120, numărul tastat ultima dată, în linia sa](shots/go-to-line.svg)

`Alt+G` cere un număr de linie și pune cursorul pe acea linie. Liniile se numără de la 1. Caseta se deschide cu
numărul tastat ultima dată.

## Margini

![Caseta Margini: marginea stângă 0, marginea dreaptă 72 și indentarea paragrafului 4](shots/margins.svg)

*Editare > Paragraf > Margini* stabilește cele trei numere între care lucrează formatarea paragrafelor. Ele se aplică
doar acestei ferestre de editor; valorile inițiale vin din configurarea editorului.

- *Marg. stângă* este coloana la care începe fiecare linie.
- *Marg. dreaptă* este ultima coloană la care poate ajunge o linie.
- *Paragraf* este coloana la care începe prima linie a unui paragraf.

Pentru a formata un paragraf, marcați-l ca bloc și apăsați `Alt+J` pentru a-l alinia la ambele margini, `Alt+L`
pentru a-l alinia la marginea stângă, `Alt+R` la cea dreaptă, sau `Alt+C` pentru a-l centra. Întregul bloc este tratat
ca un singur paragraf.

## Evidențierea sintaxei

Editorul și vizualizatorul colorează textul unui program, al unei pagini web, al unui fișier de configurare și al
multor altora după ce reprezintă fiecare parte. Ce colorare primește un fișier se decide după numele lui, în
`highlight.ini`, iar pentru un script fără o terminație cunoscută, după prima lui linie, cum ar fi `#!/bin/sh`:
*Opțiuni > Editare fișier evidențiere* deschide acel fișier în editor.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Fiecare secțiune este o [mască de fișiere](panels.md#măști-de-fișiere). Prima secțiune care se potrivește fișierului și
  numește un `lexer` alege limbajul; un fișier pe care nu îl ia nicio secțiune este lăsat în seama lui Pygments, care
  ghicește.
- `lexer` numește limbajul așa cum îl numește Pygments (`python3 -m pygments -L lexers` le enumeră). `none` nu
  colorează nimic; `auto` îl lasă pe Pygments să ghicească după nume și conținut.
- O secțiune poate seta și opțiunile editorului pentru acele fișiere, sub numele pe care le au în secțiunea
  `[editor]` din `navigator.ini`: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`,
  `right_margin`, `line_ending` și altele. Fiecare vine din prima secțiune potrivită care o setează. Comentariile din
  fișier le enumeră pe toate. Un fișier editat anterior își păstrează opțiunile cu care a fost lăsat.

Pentru o singură fereastră, *Editare > Tip de fișier* (`Ctrl+Shift+H`) alege alt limbaj, iar *Editare > Opțiuni >
Evidențiere sintaxă* oprește și pornește colorarea. Culorile sunt cele ale temei.

## Previzualizare alăturată

*Editare > Opțiuni > Previzualizare alăturată* (`Ctrl+Shift+P`, sau `‖` pe rama de jos) arată un fișier Markdown sau
HTML redat în dreapta textului său, așa cum îl arată [vizualizarea de marcaj](viewer.md#ce-afișează-în-mod-special) a lui
`F3`, și îl ține la zi cu ce tastați. Partea redată urmează textul: partea ei de sus este cea în care se află prima
linie de text de pe ecran. Trageți linia dintre cele două pentru a lărgi oricare parte; un dublu clic le împarte din
nou în mod egal. Elementul este dezactivat (gri) pentru alte fișiere. Un fișier se redeschide cu împărțirea așa cum
ați lăsat-o.

![Editorul pe un fișier Markdown: textul în stânga, aceleași notițe redate în dreapta](shots/editor-preview.svg)

## Servere de limbaj

Un server de limbaj este un program care înțelege un limbaj -- Python, C, Rust, Go, TypeScript și altele -- și spune
ce este greșit într-un text cât timp acesta este scris. Cu *Editare > Opțiuni > Server de limbaj* activat, editorul
deschide textul pe serverul pentru tipul său de fișier, îi trimite ce tastați și subliniază ce raportează serverul. Cu
*Numere de linie* activat, un semn lângă număr arată linia: o eroare, un avertisment sau o notă.

Serverul cunoaște și numele din text: unde este definit fiecare, unde este folosit și ce este.

| Tastă | Ce face |
|---|---|
| `Alt+Down` | Merge la următoarea problemă, revenind la prima; mesajul ei apare în treacăt |
| `Alt+Up` | Merge la cea dinainte |
| `F12` | Merge acolo unde este definit numele de la cursor, deschizându-i fișierul dacă este altul -- într-un proiect, într-o filă a ferestrei proiectului; mai multe locuri sunt oferite într-o casetă |
| `Shift+F12` | Fiecare loc în care este folosit numele de la cursor, într-o casetă; alegeți unul pentru a merge la el |
| `Ctrl+Alt+Left` | Se întoarce acolo de unde a fost făcut ultimul `F12` sau ultima referință; din nou, pentru cel dinainte |
| `Ctrl+Shift+I` | Ce spune serverul despre numele de la cursor -- tipul său, documentația -- alături de el, până la următoarea tastă |
| `Ctrl+Space` | Numele care pot sta la cursor, într-o casetă sub el; tastarea restrânge lista, `Enter` pune numele ales în locul celui început. Dacă este unul singur, este inserat imediat |
| `Ctrl+Shift+Space` | Apelul în care se află cursorul: parametrii săi, cel care se tastează fiind scos în evidență |
| `Ctrl+Alt+L` | Așază textul așa cum o face serverul: indentări, spații, salturi de linie. Cu un bloc marcat, doar liniile lui, dacă serverul poate |
| `Shift+F6` | Redenumește numele de la cursor: cere noul nume, apoi îl schimbă peste tot unde este folosit |
| `Alt+Enter` | Ce oferă serverul să facă aici -- să repare problema de sub cursor, să ordoneze importurile -- într-o casetă; alegeți una pentru a o executa |

Ce modifică acestea se modifică în editor, niciodată direct pe disc: un fișier atins de modificare care nu este
deschis este deschis într-o fereastră proprie, cu textul modificat și nesalvat, ca să-l puteți examina și salva -- sau
să anulați modificarea acolo, câte un pas pentru fiecare fișier. O completare care are nevoie de un import îl aduce și
pe acesta, în același pas de anulare.

O parte vine de la sine pe măsură ce tastați: după un `.` se deschide caseta cu nume, iar după un `(` parametrii
apelului apar lângă cursor și vă urmează de la unul la altul pe măsură ce tastați virgulele -- ce caractere fac acest
lucru alege serverul.

Toate se găsesc în *Editare > Server de limbaj* și, cu un clic dreapta în text, în *Instrumentele serverului de
limbaj*, împreună cu *Probleme* (`Ctrl+Alt+P`), care enumeră toate problemele într-o casetă din care puteți alege una.
Dacă țineți mouse-ul nemișcat pe un cuvânt subliniat, apare și mesajul acestuia. `Ctrl+Shift+I` și `Ctrl+Shift+Space`
ajung la Navigator doar într-un terminal care vorbește protocolul de tastatură kitty; în rest, folosiți meniul.

Opțiunea este dezactivată pentru un editor nou; *Server de limbaj* din *Opțiuni > Configurare > Editor/vizualizator*
o activează pentru toate. Ce server rulează pentru ce fișier stabilește `lsp.ini`, aflat lângă `navigator.ini`, pe
care îl deschide *Opțiuni > Editare fișier servere de limbaj*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Fiecare secțiune este o [mască de fișiere](panels.md#măști-de-fișiere); prima care se potrivește fișierului alege
  serverul.
- `command` este linia de comandă a serverului. Gol, sau `none`, înseamnă niciun server pentru acele fișiere.
- `language` este numele limbajului așa cum îl cunosc serverele.
- `roots` numește fișierele sau directoarele care marchează directorul de sus al unui proiect, căutate din directorul
  fișierului în sus. Un server este pornit o singură dată pentru fiecare proiect și împărțit de toate fișierele din el,
  și este oprit la un minut după ce i se închide ultimul fișier.

Fișierul enumeră serverele obișnuite: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` și `jdtls`. Ele nu fac parte din Navigator: instalați-le pe cele pe care
le doriți. Despre unul care nu este instalat vi se spune o singură dată, când un fișier îl cere prima dată. Doar
fișierele de pe disc sunt deschise pe un server; un fișier de pe o unitate la distanță sau dintr-o arhivă este editat
ca înainte.

## Proiecte

![Un proiect: arborele directorului său în stânga, două fișiere în file și textul celui de-al doilea](shots/project.svg)

*Fișier > Proiecte > Deschidere* alege un director dintr-un [arbore](trees.md#schimbarea-directorului) și îl deschide ca
proiect: o fereastră de editor cu fișierele directorului într-un arbore în stânga și câte o filă pentru fiecare fișier
deschis deasupra textului. Directorul poate fi pe disc sau oriunde ajunge un panou, cum ar fi un server SFTP, o arhivă
sau un container; un fișier de pe altă unitate este adus și pus înapoi când îl salvați, așa cum face `F4` acolo.

| Tastă sau mouse | Ce face |
|---|---|
| `Enter` sau un dublu clic pe un fișier din arbore | Îl deschide într-o filă, sau îi aduce fila în față |
| `Enter` pe un director, `+`, `-` | Deschide sau închide ramura |
| `Alt+F1` | Trece între arbore și text |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Fila următoare, cea dinainte |
| Un clic pe o filă | Arată fișierul ei |
| Un clic pe `×` al unei file | O închide; întreabă mai întâi dacă textul a fost modificat |
| Tragerea unei file | O mută de-a lungul benzii |
| Un clic dreapta pe o filă | *Închide*, *Închide toate*, *Închide celelalte* |
| Tragerea liniei dintre arbore și text | Lărgește sau îngustează arborele; un dublu clic îl readuce cum era |
| `Ctrl+R`, `Ctrl+H` în arbore | Recitește arborele; arată sau ascunde fișierele care încep cu punct |

Fiecare filă își păstrează propriul cursor, bloc, marcaje și istoric de anulare, iar `F2`, căutarea și meniul
*Editare* lucrează asupra filei afișate. `Ctrl+F2` salvează toate filele modificate. La închiderea ferestrei sunteți
întrebat pe rând despre fiecare fișier modificat.

*Fișier > Proiecte > Listă* enumeră proiectele deschise anterior, cele mai noi primele, așa cum face lista fișierelor
editate anterior (`Space` fixează unul, `Delete` îl uită). Un proiect se redeschide așa cum l-ați lăsat: filele sale,
cea afișată, locul din fiecare fișier, lățimea arborelui și ramurile deschise. Ultimele cinci proiecte deschise sunt
enumerate și la sfârșitul meniului *Proiecte* însuși, numerotate de la `1` la `5`.
