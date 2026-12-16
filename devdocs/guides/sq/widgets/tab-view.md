<!-- source: 3fe14bd186e9 -->
# TabView

Faqe pas një rreshti skedash, me një faqe të shfaqur në një kohë: një kuti dialogu që mban disa grupe cilësimesh. Çdo
fëmijë është një faqe, dhe skeda e tij ka si titull `title` e faqes. Një `TabPage` është faqja që nuk është asgjë më
shumë: një kontejner me titull, kontrollet e të cilit i mbajnë id-të e kutisë së dialogut.

![Një kuti dialogu me tri skeda, me faqen General të shfaqur](../../en/widgets/shots/tab-view.svg)

## Në shënjim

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

Rreshti i parë i një faqeje është vija bazë e skedave: vendosini kontrollet e saj nga `y: 1` e poshtë, si në një kuti
dialogu rreshti i parë i së cilës është korniza. Çdo id është e kutisë së dialogut, në cilëndo faqe qoftë
(`dialog.temp.value`).

## Në Python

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

Çdo widget mund të jetë faqe: një komponent i vetin me një veti `title` funksionon po aq mirë sa një `TabPage`.
Ndërroni faqet me `tabs.select(index)`, kurrë duke i caktuar `current`: `select` fsheh edhe të tjerat dhe e zhvendos
tastierën.

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `current` | `0` | Indeksi i faqes së shfaqur. Ndryshojeni me `select()`. |
| `side` | `"top"` | `top`: skeda në kuti mbi faqen; `left`: një kolonë skedash pranë saj; `simple`: tituj të thjeshtë mbi një vijë. |
| `tooltips` | `[]` | Këshilla e secilës skedë, në përputhje me faqet. |
| `joins_frame` | `False` | Nëse skajet e shiritit bien mbi kornizën e prindit, duke e takuar atë me bashkime në formë T. |
| `TabPage.title` | `""` | Titulli në skedën e faqes. |

Vetitë e stilit: `border` (`single`) për skedat dhe vijën bazë; pjesët `::tab`, `::selected`, `::arrow` dhe
`::current`.

| Metoda | Çfarë bën |
|---|---|
| `select(index)` | Shfaq vetëm faqen *index* dhe i jep asaj tastierën |
| `pages` | Faqet, sipas radhës së skedave |
| `page_of(widget)` | Faqja ku ndodhet një widget |

## Tastet

| Tasti | Çfarë bën |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Faqja tjetër ose e mëparshme, nga kudo në një faqe (edhe Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | E njëjta gjë, përveç kur i merr kontrolli që ka tastierën |
| Left, Right, Home, End | Me tastierën në shirit: një skedë tjetër |
| Tab | Nga shiriti në faqe, aty ku ishte tastiera herën e fundit në të |

Shiriti vjen i fundit në radhën e Tab-it të kutisë së dialogut, pas butonave të saj. Një klikim mbi një skedë e
përzgjedh atë; skedat që nuk nxihen lëvizin mes `←` dhe `→`.

## Shihni edhe

- [`TabView` në referencën e bibliotekës](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` në referencën e bibliotekës](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
