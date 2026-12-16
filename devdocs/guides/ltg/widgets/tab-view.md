<!-- source: 3fe14bd186e9 -->
# TabView

Lopys aiz šķierkļu rindys, radzama vīna lopa reizē: dialogs, kurā ir vairuokys īstatejumu grupys. Kotrs bārns ir lopa, i juos šķierkle tiek parakstāta ar lopys `title`. `TabPage` ir lopa, kas nav nikas vairuok: konteiners ar viersrokstu, kura vadeiklys patur dialoga id.

![Dialogs ar trejom šķierklem, radzama juo lopa General](../../en/widgets/shots/tab-view.svg)

## Īzeimēšonā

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

Lopys pyrmuo rinda ir šķierkļu pamatleineja: izkuortojit juos vadeiklys nu `y: 1` voi zemuok, kai dialogā, kura pyrmuo rinda ir juo rūmeits. Kotrs id pīdar dialogam, lai iz kuras lopys tys byutu (`dialog.temp.value`).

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

Lopa var byut kotrs lūgreiks: sovs komponents ar eipašeibu `title` der tikpat labi kai `TabPage`. Mainit lopys ar `tabs.select(index)`, nikod napīškirūt `current`: `select` ari paslēp cytys i puorvītoj tastaturu.

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `current` | `0` | Radzamuos lopys indekss. Mainit jū ar `select()`. |
| `side` | `"top"` | `top`: šķierklis rūmeišūs viersā lopai; `left`: šķierkļu stuobs blokus jai; `simple`: plyki paraksti viersā leinejai. |
| `tooltips` | `[]` | Kotrys šķierklis padūms, saskaņā ar lopom. |
| `joins_frame` | `False` | Voi jūslys gola guļ iz vacuoka rūmeiša, satīkūtīs ar jū T veida savīnuojumūs. |
| `TabPage.title` | `""` | Paraksts iz lopys šķierklis. |

Stila eipašeibys: `border` (`single`) šķierklem i pamatleinejai; daļys `::tab`, `::selected`, `::arrow` i `::current`.

| Metode | Kū dora |
|---|---|
| `select(index)` | Paruodeit tikai lopu *index* i nūdūt jai tastaturu |
| `pages` | Lopys šķierkļu seceibā |
| `page_of(widget)` | Lopa, iz kuras ir lūgreiks |

## Tausteni

| Tausteņs | Kū dora |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Nuokamuo voi īprīkšejuo lopa, nu jebkuras vītys lopā (ari Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Tys pats, ja vin vadeikla, kurai ir tastatura, jūs napajem |
| Left, Right, Home, End | Kod tastatura ir iz jūslys: cyta šķierkle |
| Tab | Nu jūslys lopā, tur, kur tastatura pādejū reizi beja |

Jūsla dialoga tabulacejis seceibā ir pādejuo, piec juo pogom. Klikšķs iz šķierklis jū izvieļ; šķierklis, kas naīteilpst, ritynojās storp `←` i `→`.

## Verīs ari

- [`TabView` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
