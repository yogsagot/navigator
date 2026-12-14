<!-- source: 3fe14bd186e9 -->
# TabView

Pàgines darrere d'una fila de pestanyes, amb una sola pàgina visible cada vegada: un quadre de diàleg que conté
diversos grups de paràmetres. Cada fill és una pàgina, i la seva pestanya porta com a rètol el `title` de la pàgina. Un
`TabPage` és la pàgina que no és res més: un contenidor amb títol els controls del qual conserven els identificadors
del quadre de diàleg.

![Un quadre de diàleg amb tres pestanyes, amb la pàgina General visible](../../en/widgets/shots/tab-view.svg)

## En marcatge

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

La primera fila d'una pàgina és la línia de base de les pestanyes: col·loqueu-ne els controls a partir de `y: 1` o
més avall, com en un quadre de diàleg la primera fila del qual és el marc. Cada identificador és del quadre de diàleg,
sigui quina sigui la pàgina on es troba (`dialog.temp.value`).

## En Python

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

Qualsevol giny pot ser una pàgina: un component propi amb una propietat `title` funciona igual de bé que un `TabPage`.
Canvieu de pàgina amb `tabs.select(index)`, mai assignant `current`: `select` també amaga les altres i mou el teclat.

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `current` | `0` | L'índex de la pàgina que es mostra. Canvieu-lo amb `select()`. |
| `side` | `"top"` | `top`: pestanyes en caixa damunt de la pàgina; `left`: una columna de pestanyes al costat; `simple`: rètols nus damunt d'una línia. |
| `tooltips` | `[]` | La indicació emergent de cada pestanya, al mateix pas que les pàgines. |
| `joins_frame` | `False` | Si els extrems de la franja descansen sobre el marc del pare i s'hi uneixen en forma de T. |
| `TabPage.title` | `""` | El rètol de la pestanya de la pàgina. |

Propietats d'estil: `border` (`single`) per a les pestanyes i la línia de base; parts `::tab`, `::selected`, `::arrow`
i `::current`.

| Mètode | Què fa |
|---|---|
| `select(index)` | Mostra només la pàgina *index* i li dona el teclat |
| `pages` | Les pàgines, en l'ordre de les pestanyes |
| `page_of(widget)` | La pàgina on és un giny |

## Tecles

| Tecla | Què fa |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | La pàgina següent o l'anterior, des de qualsevol lloc d'una pàgina (també Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | El mateix, tret que el control que té el teclat les prengui |
| Left, Right, Home, End | Amb el teclat a la franja: una altra pestanya |
| Tab | De la franja a la pàgina, on hi era el teclat l'última vegada |

La franja va l'última en l'ordre de tabulació del quadre de diàleg, després dels seus botons. Un clic en una pestanya
la selecciona; les pestanyes que no hi caben es desplacen entre `←` i `→`.

## Vegeu també

- [`TabView` a la referència de la biblioteca](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` a la referència de la biblioteca](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
