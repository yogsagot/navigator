# Meniul utilizatorului și asocierile de fișiere

## Meniul utilizatorului

`F2` deschide un meniu cu propriile dumneavoastră comenzi. Navigator caută un fișier numit `.navigator-menu.ini` în
directorul panoului și în fiecare director de deasupra lui; acesta este meniul *local*. Când nu există niciunul,
folosește meniul *global*, `menu.ini` din directorul de configurare al Navigator.

![Meniul utilizatorului cu care vine Navigator: patru comenzi și cinci submeniuri](shots/user-menu.svg)

În meniu, `F2` comută între meniul local și cel global, iar `F4` îl deschide în editor pe cel afișat.
*Opțiuni > Definire meniu global* și *Definire meniu local* le editează de asemenea.

### Scrierea unui meniu

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Caption = command` este un element. Liniile indentate de sub el sunt alte comenzi pentru același element.
- `[Name]` începe un submeniu, iar `[Name/Inner]` unul în interiorul acestuia.
- O linie care conține doar `-` este un separator.
- `~` înaintea unei litere face din ea tasta rapidă a elementului. Un titlu care începe cu `F1` până la `F12` și un
  spațiu este ales cu acea tastă.

Următoarele reprezintă fișierul de sub cursor din panoul activ:

| Scrieți | Devine |
|---|---|
| `!` | Numele fără extensie |
| `.!` | Extensia, cu punctul ei |
| `!.!` | Numele întreg |
| `!\` | Directorul, terminat cu `/` |
| `!/` | Directorul, fără `/` final |
| `!!` | Un `!` |

Aceleași cu `$` în loc de `!` reprezintă fișierul din celălalt panou, așa că scrieți `$$` pentru un `$` al
dumneavoastră. `%1` este un fișier care listează numele marcate din panoul activ, iar `%2` pe cele din celălalt panou.

`%3` până la `%9` sunt cuvinte care vă sunt cerute când elementul rulează. O linie `<Title` dă întrebării un titlu,
iar `<=text` completează un răspuns de la care să porniți.

Numele sunt puse între ghilimele pentru shell acolo unde este nevoie, așa că nu puneți ghilimele în jurul lor.
Comenzile rulează în shell-ul consolei, ca și cum le-ați fi tastat.

## Asocieri de fișiere

Încă cinci fișiere din directorul de configurare spun cum este tratat fiecare tip de fișier. Fiecare are câte o
secțiune pentru fiecare mască de fișiere.

| Fișier | Ce decide | Se editează din |
|---|---|---|
| `extensions.ini` | Ce rulează `Enter` pentru un fișier | *Opțiuni > Editare fișier extensii* |
| `viewers.ini` | Ce rulează `F3` în locul vizualizatorului | *Opțiuni > Vizualizatoare* |
| `editors.ini` | Ce rulează `F4` în locul editorului | *Opțiuni > Editoare* |
| `quickrun.ini` | Ce rulează `Ctrl+Shift+F1` până la `Ctrl+Shift+F10` | *Opțiuni > Editare fișier Quick run* |
| `highlight.ini` | Cum colorează editorul și vizualizatorul un fișier, și opțiunile editorului pentru el | *Opțiuni > Editare fișier evidențiere* |

`Alt+F3` folosește întotdeauna vizualizatorul propriu al Navigator. `Alt+F4` folosește programul din `editors.ini`
în timp ce `F4` folosește editorul Navigator, și invers; vedeți [editorul](editor.md#deschiderea-unui-fișier). Fiecare
fișier este scris cu exemple la prima pornire a Navigator. `highlight.ini` este descris la
[Evidențierea sintaxei](editor.md#evidențierea-sintaxei).
