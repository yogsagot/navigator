<!-- source: 3fe14bd186e9 -->
# TabView

Rûpel li pişt rêzeke tab-an, her carê rûpelek tê nîşandan: diyalogeke ku çend komên mîhengan digire. Her zarok
rûpelek e, û tab-a wê bi `title`-a rûpelê tê binavkirin. `TabPage` ew rûpel e ku ji vê pê ve ne tiştek e: konteynereke
bi sernav ku kontrolên wê id-yên diyalogê diparêzin.

![Diyalogek bi sê tab-an, rûpela wê ya General xuya ye](../../en/widgets/shots/tab-view.svg)

## Di nîşankirinê de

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

Rêza yekem a rûpelekê xeta bingehîn a tab-an e: kontrolên wê ji `y: 1` an jêrtir rêz bike, wekî di diyalogekê de ku
rêza wê ya yekem çarçoveya wê ye. Her id ya diyalogê ye, li ser kîjan rûpelê be jî (`dialog.temp.value`).

## Di Python-ê de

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

Her widget dikare rûpel be: pêkhateyeke xwe bi taybetmendiya `title` bi qasî `TabPage`-ê baş dixebite. Rûpelan bi
`tabs.select(index)` biguherîne, qet bi dayîna nirxekê ji `current`-ê re: `select` yên din jî vedişêre û klavyeyê
dibe.

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `current` | `0` | Îndeksa rûpela xuya. Bi `select()` biguherîne. |
| `side` | `"top"` | `top`: tab-ên di qutiyan de li ser rûpelê; `left`: stûneke tab-an li kêleka wê; `simple`: sernavên tazî li ser xetekê. |
| `tooltips` | `[]` | Şîreta her tab-ê, li gorî rûpelan. |
| `joins_frame` | `False` | Gelo serên rêzê li ser çarçoveya dêûbav in û bi tîpên T-yê pê re dibin yek. |
| `TabPage.title` | `""` | Sernavê li ser tab-a rûpelê. |

Taybetmendiyên şêwazê: `border` (`single`) ji bo tab-an û xeta bingehîn; beşên `::tab`, `::selected`, `::arrow` û
`::current`.

| Metod | Çi dike |
|---|---|
| `select(index)` | Tenê rûpela *index* nîşan dide û klavyeyê dide wê |
| `pages` | Rûpel, bi rêza tab-an |
| `page_of(widget)` | Rûpela ku widgetek li ser e |

## Bişkojk

| Bişkojk | Çi dike |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Rûpela din an ya berê, ji her derê rûpelekê (her wiha Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Heman tişt, heta ku kontrola ku klavyeyê digire wan negire |
| Left, Right, Home, End | Dema klavye li ser rêzê ye: tab-eke din |
| Tab | Ji rêzê ber bi rûpelê ve, li cihê ku klavye cara dawî lê bû |

Rêz di rêza Tab-ê ya diyalogê de herî dawî tê, piştî bişkojkên wê. Tikandinek li ser tab-ekê wê hildibijêre; tab-ên ku
cih nabin di navbera `←` û `→` de digerin.

## Binêre jî

- [`TabView` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
