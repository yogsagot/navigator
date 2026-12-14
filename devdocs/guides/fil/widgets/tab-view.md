<!-- source: 3fe14bd186e9 -->
# TabView

Mga pahina sa likod ng isang hilera ng mga tab, isang pahina ang ipinapakita sa bawat pagkakataon: isang dialog box
na may hawak na ilang grupo ng mga setting. Pahina ang bawat child, at ang caption ng tab nito ay ang `title` ng
pahina. Ang `TabPage` ay ang pahinang wala nang iba pa: isang container na may pamagat na ang mga control ay
nagpapanatili ng mga id ng dialog box.

![Isang dialog box na may tatlong tab, ipinapakita ang pahina nitong General](../../en/widgets/shots/tab-view.svg)

## Sa markup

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

Ang unang hilera ng isang pahina ay ang baseline ng mga tab: ilatag ang mga control nito mula `y: 1` o mas mababa,
gaya sa dialog box na ang unang hilera ay ang frame nito. Sa dialog box ang bawat id saanmang pahina ito naroroon
(`dialog.temp.value`).

## Sa Python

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

Maaaring maging pahina ang anumang widget: gumagana rin ang sariling component na may property na `title` gaya ng
isang `TabPage`. Magpalit ng pahina gamit ang `tabs.select(index)`, hindi kailanman sa pag-assign ng `current`:
itinatago rin ng `select` ang iba at inililipat ang keyboard.

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `current` | `0` | Ang index ng ipinapakitang pahina. Baguhin ito gamit ang `select()`. |
| `side` | `"top"` | `top`: mga tab na nakakahon sa ibabaw ng pahina; `left`: isang column ng mga tab sa tabi nito; `simple`: mga payak na caption sa ibabaw ng isang guhit. |
| `tooltips` | `[]` | Ang tooltip ng bawat tab, kaagapay ng mga pahina. |
| `joins_frame` | `False` | Kung nakapatong ang mga dulo ng strip sa frame ng parent, nagtatagpo rito sa mga tee. |
| `TabPage.title` | `""` | Ang caption sa tab ng pahina. |

Mga style property: `border` (`single`) para sa mga tab at sa baseline; mga part na `::tab`, `::selected`, `::arrow`
at `::current`.

| Method | Ginagawa nito |
|---|---|
| `select(index)` | Ipakita nang mag-isa ang pahinang *index* at ibigay dito ang keyboard |
| `pages` | Ang mga pahina, sa pagkakasunod ng mga tab |
| `page_of(widget)` | Ang pahinang kinaroroonan ng isang widget |

## Mga key

| Key | Ginagawa nito |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Ang susunod o naunang pahina, mula saanman sa isang pahina (pati Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Pareho, maliban kung kinukuha ang mga ito ng control na may hawak ng keyboard |
| Left, Right, Home, End | Kapag nasa strip ang keyboard: ibang tab |
| Tab | Mula sa strip papasok sa pahina, kung saan huling naroon ang keyboard |

Huli ang strip sa Tab order ng dialog box, pagkatapos ng mga button nito. Pinipili ng pag-click sa isang tab ang tab
na iyon; nag-i-scroll sa pagitan ng `←` at `→` ang mga tab na hindi kumakasya.

## Tingnan din

- [`TabView` sa sanggunian ng library](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` sa sanggunian ng library](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
