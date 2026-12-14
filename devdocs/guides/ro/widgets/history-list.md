<!-- source: 712ab3f62a2c -->
# HistoryList

Lista liniilor tastate înainte, desfășurată peste o linie de introducere de butonul `▐↓▌` de lângă ea: `THistory` și
`THistoryWindow` din Turbo Vision. Dumneavoastră așezați butonul, un `History`; lista, un `HistoryList`, este ce
deschide acesta. Toate butoanele care numesc același `history_id` împart o singură listă, păstrată în baza de date de
la o sesiune la alta.

![O casetă de dialog „Find” cu istoricul desfășurat peste linie, cursorul fiind pe a doua intrare](../../en/widgets/shots/history-list.svg)

## În marcaj

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask what to look for, offering what was looked for before.
FindDialog(Dialog):
    modal_width: 44
    modal_height: 12
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~T~ext to find"
        link: text

    InputLine:
        id: text
        x: 3
        y: 3
        anchors:
            right: 6

    History:
        link: text
        history_id: "find"
        y: 3
        width: 3
        anchors:
            right: 3
```

Butonul vine imediat după linia sa și o numește prin `link`. Un [Field](field.md) este un titlu, o linie și acest
buton laolaltă: `history_id: "find"` pe un câmp este tot ce trebuie.

## În Python

<!-- shot: 48x14 -->
```python
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    for earlier in ("TODO", "def render", "class Widget", "import asyncio"):
        HISTORY.add("find", earlier)          # newest first: "import asyncio" on top
    dialog = Dialog(title="Find", modal_width=44, modal_height=12)
    text = InputLine(parent=dialog, x=3, y=3, width=35, value="on_key")
    Label(parent=dialog, x=2, y=2, width=20, text="~T~ext to find", link=text)
    History(parent=dialog, x=38, y=3, width=3, link=text, history_id="find")
    return dialog
```

`HISTORY` este depozitul pe care îl folosește fiecare buton: `add(id, text)` pune o linie deasupra (o listă păstrează
douăzeci, cele mai noi primele), `entries(id)` o citește înapoi, `remove` și `clear` uită. Lista din imagine a fost
desfășurată de `History.open()`, cum face Down în linie. Aceasta a înregistrat mai întâi propriul `on_key` al
liniei, deci lista se deschide pe a doua intrare, cea de dinainte.

Nu mai trebuie făcut nimic pentru a memora ce se tastează: acceptarea casetei de dialog înregistrează fiecare linie
care are un istoric, iar anularea ei nu înregistrează nimic. Apelați `button.record()` pentru a o face singur.

### În schimb, o listă fixă

Un buton căruia i se dau `choices` desfășoară acestea în locul unui istoric: o listă pe care o furnizează programul,
de exemplu utilizatorii cărora li se poate da un fișier. Nu înregistrează nimic, se deschide pe intrarea pe care o
conține deja linia, iar tastarea caută în ea.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Proprietăți

`History`, butonul:

| Proprietate | Implicit | Ce este |
|---|---|---|
| `link` | `None` | [InputLine](input-line.md) al cărui text îl memorează și îl înlocuiește. |
| `history_id` | `""` | Care listă; toate butoanele care numesc același id o împart. |
| `choices` | `[]` | O listă fixă de desfășurat în locul istoricului, când nu este goală. |

`store` este `HistoryStore` pe care îl citește, `HISTORY`, dacă programul nu furnizează altul. `HistoryList` pe care
îl desfășoară este un [ListViewer](list-viewer.md) cu o coloană mai lat decât linia de fiecare parte și cu opt
rânduri înălțime, decupat la marginile casetei de dialog.

## Evenimente și taste

| Tastă | Ce face |
|---|---|
| Down în linie sau un clic pe `▐↓▌` | Înregistrează linia și desfășoară lista |
| Enter, un dublu clic | Pune intrarea în linie, selectată în întregime, astfel încât tastarea o înlocuiește |
| Esc | Închide lista; linia rămâne cum era |
| Del | Uită intrarea de sub cursor (numai la un istoric) |
| Tastare | Caută într-o listă `choices`: prima intrare care începe astfel |

## Vedeți și

- [`History` și `HistoryList` în referința bibliotecii](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Baza de date](../12-database.md)
