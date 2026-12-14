<!-- source: 3fe14bd186e9 -->
# TabView

Strani za vrstico zavihkov, prikazana je po ena stran naenkrat: pogovorno okno, ki vsebuje več skupin nastavitev.
Vsak otrok je stran, njen zavihek pa ima za napis `title` strani. `TabPage` je stran, ki ni nič drugega: vsebnik z
naslovom, katerega kontrolniki obdržijo id-je pogovornega okna.

![Pogovorno okno s tremi zavihki, prikazana stran General](../../en/widgets/shots/tab-view.svg)

## V oznakah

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

Prva vrstica strani je osnovna črta zavihkov: kontrolnike na njej razporedite od `y: 1` navzdol, kot v pogovornem
oknu, katerega prva vrstica je njegov okvir. Vsak id pripada pogovornemu oknu, ne glede na to, na kateri strani je
(`dialog.temp.value`).

## V Pythonu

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

Stran je lahko kateri koli gradnik: lastna komponenta z lastnostjo `title` deluje enako dobro kot `TabPage`. Strani
menjajte s `tabs.select(index)`, nikoli s prirejanjem `current`: `select` tudi skrije ostale in premakne tipkovnico.

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `current` | `0` | Indeks prikazane strani. Spremenite ga s `select()`. |
| `side` | `"top"` | `top`: zavihki v okvirjih nad stranjo; `left`: stolpec zavihkov ob njej; `simple`: goli napisi nad črto. |
| `tooltips` | `[]` | Namig (tooltip) vsakega zavihka, vzporedno s stranmi. |
| `joins_frame` | `False` | Ali konca vrstice zavihkov ležita na okvirju starša in se z njim stikata v odcepih. |
| `TabPage.title` | `""` | Napis na zavihku strani. |

Slogovne lastnosti: `border` (`single`) za zavihke in osnovno črto; deli `::tab`, `::selected`, `::arrow` in
`::current`.

| Metoda | Kaj naredi |
|---|---|
| `select(index)` | Prikaže samo stran *index* in ji preda tipkovnico |
| `pages` | Strani, v vrstnem redu zavihkov |
| `page_of(widget)` | Stran, na kateri je gradnik |

## Tipke

| Tipka | Kaj naredi |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Naslednja ali prejšnja stran, od koder koli na strani (tudi Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Enako, razen če ju prevzame kontrolnik, ki ima tipkovnico |
| Left, Right, Home, End | Ko je tipkovnica na vrstici zavihkov: drug zavihek |
| Tab | Z vrstice zavihkov na stran, tja, kjer je bila na njej nazadnje tipkovnica |

Vrstica zavihkov je v vrstnem redu tipke Tab v pogovornem oknu zadnja, za njegovimi gumbi. Klik na zavihek ga izbere;
zavihki, ki ne gredo nanjo, se drsijo med `←` in `→`.

## Glejte tudi

- [`TabView` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
