<!-- source: 3fe14bd186e9 -->
# TabView

Fitxa-errenkada baten atzean dauden orriak, aldi berean orri bakarra erakutsita: ezarpen-talde batzuk dituen
elkarrizketa-koadro bat. Haur bakoitza orri bat da, eta bere fitxak orriaren `title` du etiketa gisa. `TabPage` bat
besterik ez den orria da: izenburudun edukiontzi bat, bere kontrolek elkarrizketa-koadroaren id-ak mantentzen
dituztela.

![Hiru fitxa dituen elkarrizketa-koadroa, General orria erakusten duela](../../en/widgets/shots/tab-view.svg)

## Markaketan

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

Orri baten lehen errenkada fitxen oinarri-lerroa da: antolatu bere kontrolak `y: 1` posiziotik edo beherago,
lehen errenkada markoa duen elkarrizketa-koadro batean bezala. Id guztiak elkarrizketa-koadroarenak dira, edozein
orritan daudela ere (`dialog.temp.value`).

## Pythonen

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

Edozein widget izan daiteke orri bat: `title` propietatea duen osagai propio batek `TabPage` batek bezain ondo
funtzionatzen du. Aldatu orriz `tabs.select(index)` deiarekin, inoiz ez `current` esleituz: `select` metodoak
gainerakoak ezkutatu eta teklatua ere mugitzen du.

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `current` | `0` | Erakusten den orriaren indizea. Aldatu `select()` metodoarekin. |
| `side` | `"top"` | `top`: fitxa koadrodunak orriaren gainean; `left`: fitxa-zutabe bat haren ondoan; `simple`: etiketa soilak marra baten gainean. |
| `tooltips` | `[]` | Fitxa bakoitzaren aholkua, orriekin bat. |
| `joins_frame` | `False` | Barraren muturrak gurasoaren markoaren gainean dauden, harekin T formako elkarguneetan elkartuz. |
| `TabPage.title` | `""` | Orriaren fitxako etiketa. |

Estilo-propietateak: `border` (`single`) fitxetarako eta oinarri-lerrorako; zatiak `::tab`, `::selected`, `::arrow`
eta `::current`.

| Metodoa | Zer egiten duen |
|---|---|
| `select(index)` | Erakutsi *index* orria bakarrik eta eman teklatua |
| `pages` | Orriak, fitxen ordenan |
| `page_of(widget)` | Widget bat zein orritan dagoen |

## Teklak

| Tekla | Zer egiten duen |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Hurrengo edo aurreko orria, orri bateko edozein lekutatik (baita Ctrl+Tab, Ctrl+Shift+Tab ere) |
| PgDn, PgUp | Gauza bera, teklatua duen kontrolak hartzen ez baditu |
| Left, Right, Home, End | Teklatua barran dagoela: beste fitxa bat |
| Tab | Barratik orrira, teklatua azken aldiz egon zen lekura |

Barra elkarrizketa-koadroaren Tab ordenako azkena da, bere botoien ondoren. Fitxa batean klik eginez hautatzen da;
sartzen ez diren fitxak `←` eta `→` artean korritzen dira.

## Ikusi hauek ere

- [`TabView` liburutegiaren erreferentzian](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` liburutegiaren erreferentzian](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
