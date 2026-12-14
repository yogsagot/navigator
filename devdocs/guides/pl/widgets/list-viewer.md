<!-- source: 5b7e60cc24ee -->
# ListViewer

Przewijana lista z kursorem we własnej ramce: `TListViewer` z Turbo Vision. Sama rysuje swoje wiersze, więc wiersz
jest dowolną wartością, nigdy widżetem; pasek przewijania pojawia się na prawej krawędzi ramki, gdy lista jest
dłuższa niż liczba jej wierszy. [TreeView](tree-view.md), [FileList](file-list.md) i [HistoryList](history-list.md)
są listami tego rodzaju.

![Lista schematów kolorów w oknie dialogowym, kursor na „nord”](../../en/widgets/shots/list-viewer.svg)

## W znacznikach

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

#: Pick a colour scheme.
SchemeDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colour scheme"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~S~chemes"
        link: schemes

    ListViewer:
        id: schemes
        framed: False
        x: 3
        y: 3
        height: 6
        anchors:
            right: 3
        items: ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]
```

W oknie dialogowym lista obywa się bez własnej ramki (`framed: False`), tak jak w DOS Navigatorze: ramka okna
dialogowego wystarcza, a pasek przewijania zajmuje ostatnią kolumnę. `items` i `cursor` dostają wartość początkową,
nigdy nie są wiązane: lista sama przesuwa kursor, a listę się zastępuje, a nie zmienia w miejscu, żeby zmiana została
zauważona (`schemes.items = [*schemes.items, "ember"]`).

## W Pythonie

<!-- shot: 42x16 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

SCHEMES = ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]


def example() -> Dialog:
    dialog = Dialog(title="Colour scheme", modal_width=36, modal_height=14)
    schemes = ListViewer(parent=dialog, x=3, y=3, width=30, height=6, framed=False, items=SCHEMES, cursor=3)
    Label(parent=dialog, x=2, y=2, width=20, text="~S~chemes", link=schemes)
    schemes.focus()
    return dialog
```

`selected` to element pod kursorem (`schemes.selected == "nord"`) albo `None` na pustej liście.

To, co mówi wiersz, podpisy ramki i znaczenie Enter, to metody do przesłonięcia:

```python
from typing import Any

from navml.widgets.dialog.list_viewer import ListViewer


class SchemeList(ListViewer):
    def row_text(self, index: int, item: Any) -> str:
        return f" {index + 1}. {item}"       # str(item) by default

    def title_text(self) -> str:
        return "Schemes"                     # written into the top frame

    def footer_text(self) -> str:
        return f"{len(self.items)} schemes"  # written into the bottom frame

    async def choose(self) -> bool:
        """Enter, or a double click on a row: close the dialog with it."""
        self.parent.close(self.selected)
        return True
```

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `items` | `[]` | Co jest wyświetlane. Wartość początkowa, nigdy wiązana; żeby to zmienić, należy to zastąpić. |
| `cursor` | `0` | Wiersz, na którym stoi kursor. Wartość początkowa, nigdy wiązana. |
| `scroll` | `0` | Pierwszy pokazany wiersz; sam podąża za kursorem. |
| `header` | `0` | Wiersze zachowane pod górną krawędzią ramki, na nagłówki kolumn. |
| `framed` | `True` | Czy lista rysuje własną ramkę; bez niej pasek przewijania zajmuje ostatnią kolumnę. |
| `tooltips` | `[]` | Podpowiedź (tooltip) dla każdego elementu, w kolejności elementów. |
| `page_keys` | `True` | Czy PgUp i PgDn przewijają listę o stronę; wyłączone przekazują je dalej na zewnątrz (do widoku kart). |
| `error` | `None` | Komunikat pokazywany zamiast wierszy. |

Wiersz kursora jest widoczny tylko wtedy, gdy lista ma klawiaturę.

## Klawisze

| Klawisz | Co robi |
|---|---|
| Up, Down | Poprzedni lub następny wiersz |
| PgUp, PgDn | Strona w górę lub w dół |
| Home, End | Pierwszy lub ostatni wiersz |
| Enter | `choose()`: nic, dopóki podklasa nie postanowi inaczej |

Kliknięcie przesuwa kursor, a przytrzymany przycisk go przeciąga, przewijając poza krawędziami; dwuklik to
`choose()`; kółko myszy przewija o trzy wiersze.

## Zobacz też

- [`ListViewer` w dokumentacji biblioteki](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Okna dialogowe i kontrolki](../09-dialogs-and-controls.md)
