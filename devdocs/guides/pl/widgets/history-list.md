<!-- source: 712ab3f62a2c -->
# HistoryList

Lista wcześniej wpisanych wierszy, rozwijana nad wierszem wprowadzania przez przycisk `▐↓▌` obok niego: `THistory`
i `THistoryWindow` z Turbo Vision. Umieszcza się przycisk, `History`; lista, `HistoryList`, to to, co on otwiera.
Wszystkie przyciski o tym samym `history_id` dzielą jedną listę, przechowywaną w bazie danych między sesjami.

![Okno dialogowe „Find” z historią rozwiniętą nad wierszem, kursor na drugiej pozycji](../../en/widgets/shots/history-list.svg)

## W znacznikach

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

Przycisk stoi zaraz po swoim wierszu i nazywa go przez `link`. [Field](field.md) to podpis, wiersz i ten przycisk
w jednym: na polu wystarczy `history_id: "find"`.

## W Pythonie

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

`HISTORY` to magazyn, którego używa każdy przycisk: `add(id, text)` kładzie wiersz na wierzchu (lista trzyma
dwadzieścia, najnowsze pierwsze), `entries(id)` odczytuje ją z powrotem, `remove` i `clear` zapominają. Lista na
obrazie została rozwinięta przez `History.open()`, tak jak robi to Down w wierszu. Najpierw zapisała własne `on_key`
wiersza, więc lista otwiera się na drugiej pozycji, tej wcześniejszej.

Nic więcej nie trzeba robić, żeby zapamiętać, co wpisano: zatwierdzenie okna dialogowego zapisuje każdy wiersz z
historią, a anulowanie nie zapisuje niczego. Żeby zrobić to samodzielnie, wywołuje się `button.record()`.

### Zamiast tego stała lista

Przycisk, który dostał `choices`, rozwija je zamiast historii: listę, którą podaje program, na przykład
użytkowników, którym można oddać plik. Niczego nie zapisuje, otwiera się na pozycji, którą wiersz już zawiera, a
pisanie ją przeszukuje.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Właściwości

`History`, przycisk:

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `link` | `None` | [InputLine](input-line.md), którego tekst zapamiętuje i zastępuje. |
| `history_id` | `""` | Która lista; dzielą ją wszystkie przyciski o tym samym identyfikatorze. |
| `choices` | `[]` | Stała lista rozwijana zamiast historii, gdy nie jest pusta. |

`store` to `HistoryStore`, który czyta: `HISTORY`, chyba że program poda inny. Rozwijana przez niego `HistoryList`
to [ListViewer](list-viewer.md) o kolumnę szerszy od wiersza z każdej strony i wysoki na osiem wierszy, przycięty do
okna dialogowego.

## Zdarzenia i klawisze

| Klawisz | Co robi |
|---|---|
| Down w wierszu albo kliknięcie `▐↓▌` | Zapisuje wiersz i rozwija listę |
| Enter, dwuklik | Wstawia pozycję do wiersza, zaznaczoną w całości, więc pisanie ją zastępuje |
| Esc | Zamyka listę; wiersz zostaje taki, jak był |
| Del | Zapomina pozycję pod kursorem (tylko w historii) |
| Pisanie | Przeszukuje listę `choices`: pierwsza pozycja, która tak się zaczyna |

## Zobacz też

- [`History` i `HistoryList` w dokumentacji biblioteki](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Baza danych](../12-database.md)
