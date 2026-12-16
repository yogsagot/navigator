<!-- source: 712ab3f62a2c -->
# HistoryList

A lista das liñas tecleadas antes, despregada sobre unha liña de entrada polo botón `▐↓▌` que hai ao seu lado: o
`THistory` e o `THistoryWindow` de Turbo Vision. Vostede coloca o botón, un `History`; a lista, un `HistoryList`, é o
que este abre. Todos os botóns que nomean o mesmo `history_id` comparten unha lista, gardada na base de datos entre
sesións.

![Unha caixa de diálogo «Find» co seu historial despregado sobre a liña, o cursor na segunda entrada](../../en/widgets/shots/history-list.svg)

## En marcado

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask what to look for, offering what was looked for before.
FindDialog(Dialog):
    modal_width: 44
    modal_height: 12
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~T~ext to find"
        link: text

    InputLine:
        id: text
        x: 3
        y: 3
        anchors:
            right: 6

    History:
        link: text
        history_id: "find"
        y: 3
        width: 3
        anchors:
            right: 3
```

O botón vai xusto despois da súa liña e nomea a liña con `link`. Un [Field](field.md) é un rótulo, unha liña e este
botón nun só: `history_id: "find"` nun campo é todo o que fai falta.

## En Python

<!-- shot: 48x14 -->
```python
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    for earlier in ("TODO", "def render", "class Widget", "import asyncio"):
        HISTORY.add("find", earlier)          # newest first: "import asyncio" on top
    dialog = Dialog(title="Find", modal_width=44, modal_height=12)
    text = InputLine(parent=dialog, x=3, y=3, width=35, value="on_key")
    Label(parent=dialog, x=2, y=2, width=20, text="~T~ext to find", link=text)
    History(parent=dialog, x=38, y=3, width=3, link=text, history_id="find")
    return dialog
```

`HISTORY` é o almacén que usan todos os botóns: `add(id, text)` pon unha liña arriba (unha lista garda vinte, a máis
recente primeiro), `entries(id)` le unha de volta, `remove` e `clear` esquecen. A lista da imaxe despregouna
`History.open()`, como fai Down na liña. Gardou primeiro o propio `on_key` da liña, así que a lista ábrese na segunda
entrada, a anterior.

Non hai que facer nada máis para lembrar o que se teclea: aceptar a caixa de diálogo garda todas as liñas que teñen
historial, e cancelala non garda nada. Chame a `button.record()` para facelo vostede mesmo.

### No seu lugar, unha lista fixa

Un botón ao que se lle dan `choices` desprega estas no lugar dun historial: unha lista que lle pasa o programa, como
os usuarios aos que se pode dar un ficheiro. Non garda nada, ábrese na entrada que xa contén a liña, e teclear busca
nela.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Propiedades

`History`, o botón:

| Propiedade | Por defecto | Que é |
|---|---|---|
| `link` | `None` | A [InputLine](input-line.md) cuxo texto lembra e substitúe. |
| `history_id` | `""` | Que lista; todos os botóns que nomean o mesmo id compártena. |
| `choices` | `[]` | Unha lista fixa que despregar no lugar do historial, cando non está baleira. |

`store` é o `HistoryStore` que le, `HISTORY` salvo que un programa lle pase outro. O `HistoryList` que desprega é un
[ListViewer](list-viewer.md) unha columna máis ancho que a liña por cada lado e de oito filas de alto, recortado á
caixa de diálogo.

## Eventos e teclas

| Tecla | Que fai |
|---|---|
| Down na liña, ou un clic en `▐↓▌` | Garda a liña e desprega a lista |
| Enter, un dobre clic | Pon a entrada na liña, seleccionada enteira, para que teclear a substitúa |
| Esc | Pecha a lista; a liña queda como estaba |
| Del | Esquece a entrada baixo o cursor (só nun historial) |
| Teclear | Busca nunha lista `choices`: a primeira entrada que comeza así |

## Vexa tamén

- [`History` e `HistoryList` na referencia da biblioteca](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [A base de datos](../12-database.md)
