<!-- source: 3fe14bd186e9 -->
# TabView

Lapas aiz cilņu rindas, redzama viena lapa vienlaikus: dialogs, kurā ir vairākas iestatījumu grupas. Katrs bērns ir
lapa, un tā cilnes uzraksts ir lapas `title`. `TabPage` ir lapa, kas nav nekas vairāk: konteiners ar virsrakstu,
kura vadīklas patur dialoga id.

![Dialogs ar trim cilnēm, redzama tā lapa Vispārīgi](../../en/widgets/shots/tab-view.svg)

## Iezīmēšanā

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

Lapas pirmā rinda ir cilņu pamatlīnija: izkārtojiet tās vadīklas no `y: 1` vai zemāk, kā dialogā, kura pirmā rinda
ir tā rāmis. Katrs id pieder dialogam, lai kurā lapā tas būtu (`dialog.temp.value`).

## Python kodā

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

Lapa var būt jebkurš logrīks: atsevišķs komponents ar īpašību `title` der tikpat labi kā `TabPage`. Lapas mainiet
ar `tabs.select(index)`, nekad nepiešķirot `current`: `select` arī paslēpj pārējās un pārvieto tastatūru.

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `current` | `0` | Parādītās lapas indekss. Mainiet to ar `select()`. |
| `side` | `"top"` | `top`: ierāmētas cilnes virs lapas; `left`: cilņu kolonna blakus tai; `simple`: vienkārši uzraksti virs līnijas. |
| `tooltips` | `[]` | Katras cilnes rīka padoms, atbilstoši lapām. |
| `joins_frame` | `False` | Vai joslas gali atrodas uz vecāka rāmja, savienojoties ar to T veida savienojumos. |
| `TabPage.title` | `""` | Uzraksts uz lapas cilnes. |

Stila īpašības: `border` (`single`) cilnēm un pamatlīnijai; daļas `::tab`, `::selected`, `::arrow` un `::current`.

| Metode | Ko tā dara |
|---|---|
| `select(index)` | Parāda tikai lapu *index* un nodod tai tastatūru |
| `pages` | Lapas cilņu secībā |
| `page_of(widget)` | Lapa, kurā atrodas logrīks |

## Taustiņi

| Taustiņš | Ko tas dara |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Nākamā vai iepriekšējā lapa, no jebkuras vietas lapā (arī Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Tas pats, ja vien tos neizmanto vadīkla, kurai ir tastatūra |
| Left, Right, Home, End | Kad tastatūra ir uz joslas: cita cilne |
| Tab | No joslas lapā, tur, kur tastatūra tajā bija pēdējoreiz |

Josla dialoga Tab secībā ir pēdējā, aiz tā pogām. Klikšķis uz cilnes to izvēlas; cilnes, kas neietilpst, ritinās
starp `←` un `→`.

## Skatīt arī

- [`TabView` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
