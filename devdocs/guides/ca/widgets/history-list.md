<!-- source: 712ab3f62a2c -->
# HistoryList

La llista de línies escrites abans, desplegada damunt d'una línia d'entrada pel botó `▐↓▌` que té al costat: el
`THistory` i el `THistoryWindow` de Turbo Vision. Vós hi col·loqueu el botó, un `History`; la llista, una
`HistoryList`, és el que obre. Tots els botons que anomenen el mateix `history_id` comparteixen una sola llista, que es
desa a la base de dades d'una sessió a l'altra.

![Un diàleg «Find» amb el seu historial desplegat damunt de la línia, el cursor a la segona entrada](../../en/widgets/shots/history-list.svg)

## En marcatge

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

El botó va just després de la seva línia i l'anomena amb `link`. Un [Field](field.md) és un rètol, una línia i aquest
botó en un de sol: n'hi ha prou amb `history_id: "find"` en un camp.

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

`HISTORY` és el magatzem que fan servir tots els botons: `add(id, text)` posa una línia al capdamunt (una llista en
guarda vint, la més nova primer), `entries(id)` en llegeix una, `remove` i `clear` les obliden. La llista de la imatge
l'ha desplegada `History.open()`, com fa Down a la línia. Primer ha desat el mateix `on_key` de la línia, de manera que
la llista s'obre a la segona entrada, l'anterior.

No cal fer res més per recordar el que s'escriu: acceptar el diàleg desa totes les línies que tenen historial, i
cancel·lar-lo no desa res. Crideu `button.record()` per fer-ho vós mateix.

### En canvi, una llista fixa

Un botó al qual es donen `choices` desplega aquestes opcions en lloc d'un historial: una llista que proporciona el
programa, com ara els usuaris als quals es pot cedir un fitxer. No desa res, s'obre a l'entrada que ja conté la línia,
i escriure-hi fa una cerca.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Propietats

`History`, el botó:

| Propietat | Per defecte | Què és |
|---|---|---|
| `link` | `None` | La [InputLine](input-line.md) el text de la qual recorda i substitueix. |
| `history_id` | `""` | Quina llista; tots els botons que anomenen el mateix identificador la comparteixen. |
| `choices` | `[]` | Una llista fixa per desplegar en lloc de l'historial, quan no és buida. |

`store` és el `HistoryStore` que llegeix, `HISTORY` tret que un programa en proporcioni un altre. La `HistoryList`
que desplega és un [ListViewer](list-viewer.md) una columna més ample que la línia per cada costat i de vuit files
d'alçada, retallat al diàleg.

## Esdeveniments i tecles

| Tecla | Què fa |
|---|---|
| Down a la línia, o un clic a `▐↓▌` | Desa la línia i desplega la llista |
| Enter, un doble clic | Posa l'entrada a la línia, seleccionada sencera, de manera que escriure la substitueix |
| Esc | Tanca la llista; la línia queda com era |
| Del | Oblida l'entrada sota el cursor (només en un historial) |
| Escriure | Cerca en una llista `choices`: la primera entrada que comença així |

## Vegeu també

- [`History` i `HistoryList` a la referència de la biblioteca](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [La base de dades](../12-database.md)
