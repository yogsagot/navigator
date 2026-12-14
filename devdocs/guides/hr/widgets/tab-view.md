<!-- source: 3fe14bd186e9 -->
# TabView

Stranice iza retka kartica, od kojih se istodobno prikazuje jedna: dijaloški okvir koji sadrži nekoliko skupina
postavki. Svako dijete je stranica, a njegova kartica nosi natpis `title` stranice. `TabPage` je stranica koja nije
ništa više od toga: spremnik s naslovom čije kontrole zadržavaju id-ove dijaloškog okvira.

![Dijaloški okvir s tri kartice, prikazana je stranica General](../../en/widgets/shots/tab-view.svg)

## U označavanju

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

Prvi redak stranice osnovna je crta kartica: kontrole na njoj rasporedite od `y: 1` ili niže, kao u dijaloškom okviru
čiji je prvi redak njegov okvir. Svaki id pripada dijaloškom okviru, na kojoj god stranici bio (`dialog.temp.value`).

## U Pythonu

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

Bilo koji widget može biti stranica: vlastita komponenta sa svojstvom `title` radi jednako dobro kao `TabPage`.
Stranice mijenjajte s `tabs.select(index)`, nikad dodjeljivanjem `current`: `select` također skriva ostale i premješta
tipkovnicu.

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `current` | `0` | Indeks prikazane stranice. Mijenjajte ga sa `select()`. |
| `side` | `"top"` | `top`: kartice u okvirima iznad stranice; `left`: stupac kartica pokraj nje; `simple`: goli natpisi iznad crte. |
| `tooltips` | `[]` | Savjet (tooltip) svake kartice, usklađen sa stranicama. |
| `joins_frame` | `False` | Leže li krajevi trake na okviru roditelja, spajajući se s njim u spojnicama oblika T. |
| `TabPage.title` | `""` | Natpis na kartici stranice. |

Svojstva stila: `border` (`single`) za kartice i osnovnu crtu; dijelovi `::tab`, `::selected`, `::arrow` i
`::current`.

| Metoda | Što radi |
|---|---|
| `select(index)` | Prikazuje samo stranicu *index* i daje joj tipkovnicu |
| `pages` | Stranice, redoslijedom kartica |
| `page_of(widget)` | Stranica na kojoj je widget |

## Tipke

| Tipka | Što radi |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Sljedeća ili prethodna stranica, s bilo kojeg mjesta na stranici (također Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Isto, osim ako ih preuzme kontrola koja ima tipkovnicu |
| Left, Right, Home, End | Kad je tipkovnica na traci: druga kartica |
| Tab | S trake u stranicu, ondje gdje je tipkovnica posljednji put bila na njoj |

Traka dolazi posljednja u redoslijedu tipke Tab u dijaloškom okviru, nakon njegovih gumba. Klik na karticu odabire je;
kartice koje ne stanu pomiču se između `←` i `→`.

## Vidi također

- [`TabView` u referentnom priručniku knjižnice](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` u referentnom priručniku knjižnice](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
