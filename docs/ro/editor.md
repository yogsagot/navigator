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
