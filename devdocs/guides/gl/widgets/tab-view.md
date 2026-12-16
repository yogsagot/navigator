<!-- source: 3fe14bd186e9 -->
# TabView

Páxinas detrás dunha fila de lapelas, cunha soa páxina á vista cada vez: unha caixa de diálogo que contén varios
grupos de axustes. Cada fillo é unha páxina, e a súa lapela leva como rótulo o `title` da páxina. Un `TabPage` é a
páxina que non é nada máis: un contedor con título cuxos controis conservan os ids da caixa de diálogo.

![Unha caixa de diálogo con tres lapelas, mostrando a súa páxina General](../../en/widgets/shots/tab-view.svg)

## En marcado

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

A primeira fila dunha páxina é a liña base das lapelas: dispoña os seus controis a partir de `y: 1` ou máis abaixo,
como nunha caixa de diálogo cuxa primeira fila é o seu marco. Cada id é da caixa de diálogo, sexa cal sexa a páxina
na que estea (`dialog.temp.value`).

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

Calquera widget pode ser unha páxina: un compoñente propio cunha propiedade `title` funciona tan ben coma un
`TabPage`. Cambie de páxina con `tabs.select(index)`, nunca asignando `current`: `select` tamén oculta as outras e
move o teclado.

## Propiedades

| Propiedade | Por defecto | Que é |
|---|---|---|
| `current` | `0` | O índice da páxina que se mostra. Cámbiea con `select()`. |
| `side` | `"top"` | `top`: lapelas en caixa sobre a páxina; `left`: unha columna de lapelas ao seu lado; `simple`: rótulos sen adornos sobre unha liña. |
| `tooltips` | `[]` | A axuda emerxente de cada lapela, á par das páxinas. |
| `joins_frame` | `False` | Se os extremos da tira descansan sobre o marco do pai, uníndose a el en forma de T. |
| `TabPage.title` | `""` | O rótulo da lapela da páxina. |

Propiedades de estilo: `border` (`single`) para as lapelas e a liña base; partes `::tab`, `::selected`, `::arrow` e
`::current`.

| Método | Que fai |
|---|---|
| `select(index)` | Mostrar só a páxina *index* e darlle o teclado |
| `pages` | As páxinas, na orde das lapelas |
| `page_of(widget)` | A páxina na que está un widget |

## Teclas

| Tecla | Que fai |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | A páxina seguinte ou a anterior, desde calquera lugar dunha páxina (tamén Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | O mesmo, salvo que o control co teclado as tome |
| Left, Right, Home, End | Co teclado na tira: outra lapela |
| Tab | Da tira á páxina, onde estivo o teclado nela por última vez |

A tira vai a última na orde de Tab da caixa de diálogo, despois dos seus botóns. Un clic nunha lapela selecciónaa;
as lapelas que non caben desprázanse entre `←` e `→`.

## Vexa tamén

- [`TabView` na referencia da biblioteca](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` na referencia da biblioteca](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
