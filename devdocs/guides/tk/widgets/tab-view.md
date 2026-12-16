<!-- source: 3fe14bd186e9 -->
# TabView

Bölümler hatarynyň aňyrsyndaky sahypalar, bir wagtda bir sahypa görkezilýär: birnäçe topar sazlamany saklaýan dialog
penjiresi. Her çaga sahypadyr, onuň bölüminiň ýazgysy bolsa sahypanyň `title`-idir. `TabPage` mundan başga hiç zat
bolmadyk sahypadyr: dolandyryş elementleri dialog penjiresiniň id-lerini saklaýan sözbaşyly konteýner.

![Üç bölümli dialog penjiresi, onuň General sahypasy görkezilýär](../../en/widgets/shots/tab-view.svg)

## Belgilemede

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

Sahypanyň birinji setiri bölümleriň esas çyzygydyr: onuň dolandyryş elementlerini `y: 1`-den ýa-da aşakdan
ýerleşdiriň, birinji setiri çarçuwasy bolan dialog penjiresindäki ýaly. Haýsy sahypada bolsa-da, her id dialog
penjiresiniňkidir (`dialog.temp.value`).

## Python-da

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

Islendik widjet sahypa bolup biler: `title` häsiýeti bolan öz komponentiňiz hem `TabPage` ýaly işleýär. Sahypalary
`current`-e baha bermek bilen däl-de, `tabs.select(index)` bilen çalşyň: `select` beýlekileri hem gizleýär we
klawiaturany geçirýär.

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `current` | `0` | Görkezilýän sahypanyň indeksi. Ony `select()` bilen üýtgediň. |
| `side` | `"top"` | `top`: sahypanyň üstünde gutuly bölümler; `left`: onuň ýanynda bölümleriň sütüni; `simple`: çyzygyň üstünde ýönekeý ýazgylar. |
| `tooltips` | `[]` | Her bölümiň maslahaty, sahypalar bilen deň tertipde. |
| `joins_frame` | `False` | Zolagyň uçlarynyň ene-atanyň çarçuwasynda ýatyp, oňa T şekilli birleşmeler bilen goşulýandygy. |
| `TabPage.title` | `""` | Sahypanyň bölümindäki ýazgy. |

Stil häsiýetleri: bölümler we esas çyzygy üçin `border` (`single`); bölekler `::tab`, `::selected`, `::arrow` we
`::current`.

| Metod | Näme edýär |
|---|---|
| `select(index)` | Diňe *index* sahypasyny görkezmek we oňa klawiaturany bermek |
| `pages` | Bölümleriň tertibindäki sahypalar |
| `page_of(widget)` | Widjetiň duran sahypasy |

## Düwmeler

| Düwme | Näme edýär |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Sahypanyň islendik ýerinden indiki ýa-da öňki sahypa (şeýle hem Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Şol bir zat, klawiaturaly dolandyryş elementi olary almasa |
| Left, Right, Home, End | Klawiatura zolakda bolanda: başga bölüm |
| Tab | Zolakdan sahypa, onda klawiaturanyň soňky bolan ýerine |

Zolak dialog penjiresiniň Tab tertibinde iň soňda, onuň düwmelerinden soň gelýär. Bölüme basmak ony saýlaýar;
sygmaýan bölümler `←` bilen `→`-yň arasynda aýlanýar.

## Şeýle hem serediň

- [`TabView` kitaphana salgylanmasynda](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` kitaphana salgylanmasynda](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
