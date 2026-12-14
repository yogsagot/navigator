<!-- source: 3fe14bd186e9 -->
# TabView

Lapok egy fülsor mögött, egyszerre egy lap látható: egy párbeszédablak, amely a beállítások több csoportját
tartalmazza. Minden gyermek egy lap, és a lapfül felirata a lap `title` értéke. A `TabPage` az a lap, amely semmi
több: egy címmel ellátott tároló, amelynek vezérlőelemei megtartják a párbeszédablak azonosítóit.

![Egy párbeszédablak három lappal, a General lapja látható](../../en/widgets/shots/tab-view.svg)

## A jelölőnyelvben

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

Egy lap első sora a lapfülek alapvonala: a vezérlőelemeit `y: 1`-től vagy lejjebb helyezze el, ahogyan egy olyan
párbeszédablakban, amelynek első sora a kerete. Minden azonosító a párbeszédablaké, bármelyik lapon van is
(`dialog.temp.value`).

## Pythonban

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

Bármely widget lehet lap: egy saját komponens `title` tulajdonsággal ugyanúgy működik, mint egy `TabPage`. Lapot a
`tabs.select(index)` hívással váltson, sosem a `current` értékadásával: a `select` a többit el is rejti, és a
billentyűzetet is áthelyezi.

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `current` | `0` | A látható lap indexe. A `select()` hívással változtassa. |
| `side` | `"top"` | `top`: keretezett lapfülek a lap fölött; `left`: lapfülek oszlopa mellette; `simple`: puszta feliratok egy vonal fölött. |
| `tooltips` | `[]` | Az egyes lapfülek tippje, a lapok sorrendjében. |
| `joins_frame` | `False` | A sáv végei a szülő keretére esnek-e, T-elágazásokban találkozva vele. |
| `TabPage.title` | `""` | A lap fülének felirata. |

Stílustulajdonságok: `border` (`single`) a lapfülekhez és az alapvonalhoz; részek: `::tab`, `::selected`, `::arrow`
és `::current`.

| Metódus | Mit csinál |
|---|---|
| `select(index)` | Egyedül az *index* lapot mutatja, és neki adja a billentyűzetet |
| `pages` | A lapok, a lapfülek sorrendjében |
| `page_of(widget)` | A lap, amelyen egy widget van |

## Billentyűk

| Billentyű | Mit csinál |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | A következő vagy az előző lap, egy lapon bárhonnan (Ctrl+Tab, Ctrl+Shift+Tab is) |
| PgDn, PgUp | Ugyanez, hacsak a billentyűzetet birtokló vezérlőelem nem használja őket |
| Left, Right, Home, End | Ha a billentyűzet a sávon van: egy másik lapfül |
| Tab | A sávról a lapra, oda, ahol a billentyűzet legutóbb volt rajta |

A sáv a párbeszédablak Tab-sorrendjében utolsó, a gombjai után. Egy lapfülre kattintás kiválasztja; az el nem férő
lapfülek a `←` és a `→` között görgethetők.

## Lásd még

- [`TabView` a könyvtári referenciában](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` a könyvtári referenciában](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
