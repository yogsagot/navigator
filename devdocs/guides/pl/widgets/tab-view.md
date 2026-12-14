<!-- source: 3fe14bd186e9 -->
# TabView

Strony za rzędem kart, pokazywane pojedynczo: okno dialogowe, które mieści kilka grup ustawień. Każde dziecko jest
stroną, a jego karta nosi podpis z `title` strony. `TabPage` to strona i nic więcej: kontener z tytułem, którego
kontrolki zachowują identyfikatory okna dialogowego.

![Okno dialogowe z trzema kartami, pokazana strona General](../../en/widgets/shots/tab-view.svg)

## W znacznikach

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView

#: Options, a page to a group.
OptionsDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Options"

    TabView:
        id: tabs
        y: 1
        height: 8
        anchors:
            left: 0
            right: 0
        tooltips: ["How it starts", "What it shows", "Where files go"]

        TabPage:
            id: general
            title: "General"

            CheckBoxes:
                id: startup
                x: 2
                y: 2
                height: 2
                anchors:
                    right: 2
                items: ["~R~estore the desktop", "~S~how the clock"]

        TabPage:
            id: display
            title: "Display"

        TabPage:
            id: paths
            title: "Paths"

            Field:
                id: temp
                x: 2
                y: 2
                anchors:
                    right: 2
                label_text: "~T~emporary"
                label_width: 11
```

Pierwszy wiersz strony to linia bazowa kart: jej kontrolki należy rozmieszczać od `y: 1` w dół, jak w oknie
dialogowym, którego pierwszym wierszem jest ramka. Każdy identyfikator należy do okna dialogowego, niezależnie od
strony, na której leży (`dialog.temp.value`).

## W Pythonie

<!-- shot: 56x16 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView


def example() -> Dialog:
    dialog = Dialog(title="Options", modal_width=50, modal_height=13)
    tabs = TabView(parent=dialog, x=0, y=1, width=50, height=8)
    general = TabPage(parent=tabs, title="General")
    CheckBoxes(parent=general, x=2, y=2, width=44, height=2,
               items=["~R~estore the desktop", "~S~how the clock"], value=0b10)
    TabPage(parent=tabs, title="Display")
    TabPage(parent=tabs, title="Paths")
    return dialog
```

Stroną może być dowolny widżet: własny komponent z właściwością `title` działa tak samo jak `TabPage`. Strony zmienia
się przez `tabs.select(index)`, nigdy przez przypisanie `current`: `select` ukrywa też pozostałe i przenosi
klawiaturę.

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `current` | `0` | Indeks pokazywanej strony. Zmienia się go przez `select()`. |
| `side` | `"top"` | `top`: karty w ramkach nad stroną; `left`: kolumna kart obok niej; `simple`: same podpisy nad linią. |
| `tooltips` | `[]` | Podpowiedź (tooltip) każdej karty, równolegle do stron. |
| `joins_frame` | `False` | Czy końce paska leżą na ramce rodzica, łącząc się z nią rozgałęzieniami. |
| `TabPage.title` | `""` | Podpis na karcie strony. |

Właściwości stylu: `border` (`single`) dla kart i linii bazowej; części `::tab`, `::selected`, `::arrow` i
`::current`.

| Metoda | Co robi |
|---|---|
| `select(index)` | Pokazuje tylko stronę *index* i daje jej klawiaturę |
| `pages` | Strony, w kolejności kart |
| `page_of(widget)` | Strona, na której leży widżet |

## Klawisze

| Klawisz | Co robi |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Następna lub poprzednia strona, z dowolnego miejsca na stronie (także Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | To samo, chyba że przejmuje je kontrolka, która ma klawiaturę |
| Left, Right, Home, End | Gdy klawiatura jest na pasku: inna karta |
| Tab | Z paska na stronę, tam gdzie ostatnio była na niej klawiatura |

Pasek jest ostatni w kolejności Tab okna dialogowego, po przyciskach. Kliknięcie karty ją wybiera; karty, które się
nie mieszczą, przewijają się między `←` a `→`.

## Zobacz też

- [`TabView` w dokumentacji biblioteki](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` w dokumentacji biblioteki](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
