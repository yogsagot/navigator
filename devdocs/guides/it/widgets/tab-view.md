<!-- source: 3fe14bd186e9 -->
# TabView

Pagine dietro una fila di schede, una pagina mostrata alla volta: una finestra di dialogo che contiene diversi gruppi
di impostazioni. Ogni figlio è una pagina, e la sua scheda ha come didascalia il `title` della pagina. Un `TabPage` è
la pagina che non è nient'altro: un contenitore con titolo i cui controlli mantengono gli id della finestra di
dialogo.

![Una finestra di dialogo con tre schede, con la pagina General mostrata](../../en/widgets/shots/tab-view.svg)

## Nel markup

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

La prima riga di una pagina è la linea di base delle schede: disponi i suoi controlli da `y: 1` in giù, come in una
finestra di dialogo la cui prima riga è la cornice. Ogni id appartiene alla finestra di dialogo, in qualunque pagina
si trovi (`dialog.temp.value`).

## In Python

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

Qualsiasi widget può essere una pagina: un componente proprio con una proprietà `title` funziona quanto un `TabPage`.
Cambia pagina con `tabs.select(index)`, mai assegnando `current`: `select` nasconde anche le altre e sposta la
tastiera.

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `current` | `0` | L'indice della pagina mostrata. Cambialo con `select()`. |
| `side` | `"top"` | `top`: schede incorniciate sopra la pagina; `left`: una colonna di schede accanto; `simple`: didascalie semplici sopra una linea. |
| `tooltips` | `[]` | Il tooltip di ogni scheda, allineato con le pagine. |
| `joins_frame` | `False` | Se le estremità della striscia poggiano sulla cornice del genitore, incontrandola con giunzioni a T. |
| `TabPage.title` | `""` | La didascalia sulla scheda della pagina. |

Proprietà di stile: `border` (`single`) per le schede e la linea di base; parti `::tab`, `::selected`, `::arrow` e
`::current`.

| Metodo | Cosa fa |
|---|---|
| `select(index)` | Mostra solo la pagina *index* e le dà la tastiera |
| `pages` | Le pagine, nell'ordine delle schede |
| `page_of(widget)` | La pagina in cui si trova un widget |

## Tasti

| Tasto | Cosa fa |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | La pagina successiva o precedente, da qualsiasi punto di una pagina (anche Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Lo stesso, a meno che il controllo che ha la tastiera non li usi |
| Left, Right, Home, End | Con la tastiera sulla striscia: un'altra scheda |
| Tab | Dalla striscia nella pagina, dove si trovava l'ultima volta la tastiera |

La striscia viene per ultima nell'ordine di Tab della finestra di dialogo, dopo i pulsanti. Un clic su una scheda la
seleziona; le schede che non ci stanno scorrono tra `←` e `→`.

## Vedi anche

- [`TabView` nel riferimento della libreria](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` nel riferimento della libreria](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
