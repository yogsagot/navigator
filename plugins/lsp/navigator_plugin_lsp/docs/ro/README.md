# Servere de limbaj

Un server de limbaj este un program care înțelege un limbaj -- Python, C, Rust, Go, TypeScript și altele -- și spune
ce este greșit într-un text cât timp acesta este scris. Cu *Editare > Opțiuni > Server de limbaj* activat, editorul
deschide textul pe serverul pentru tipul său de fișier, îi trimite ce tastați și subliniază ce raportează serverul. Cu
*Numere de linie* activat, un semn lângă număr arată linia: o eroare, un avertisment sau o notă.

Serverul cunoaște și numele din text: unde este definit fiecare, unde este folosit și ce este.

| Tastă | Ce face |
|---|---|
| `Alt+Down` | Merge la următoarea problemă, revenind la prima; mesajul ei apare în treacăt |
| `Alt+Up` | Merge la cea dinainte |
| `F12` | Merge acolo unde este definit numele de la cursor, deschizându-i fișierul dacă este altul -- într-un proiect (pluginul *projects*), într-o filă a ferestrei proiectului; mai multe locuri sunt oferite într-o casetă |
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

Opțiunea este dezactivată pentru un editor nou; *Server de limbaj* din *Opțiuni > Setări > Server de limbaj*
o activează pentru toate. Ce server rulează pentru ce fișier stabilește `lsp.ini`, aflat lângă `navigator.ini`, pe
care îl deschide *Opțiuni > Editare fișier servere de limbaj*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Fiecare secțiune este o [mască de fișiere](../panels.md#măști-de-fișiere); prima care se potrivește fișierului alege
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
