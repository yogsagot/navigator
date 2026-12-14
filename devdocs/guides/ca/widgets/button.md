<!-- source: c05477d6bb32 -->
# Button

Una caixa que es pot prémer, amb un rètol centrat i una ombra de mig bloc: el `TButton` de Turbo Vision tal com el
dibuixa DOS Navigator. `►` i `◄` marquen el botó que premeria Enter. Quan es prem, demana la seva `command` o bé emet
un clic.

![Un quadre de diàleg amb un botó Browse al costat d'un camp, damunt d'OK i Cancel](../../en/widgets/shots/button.svg)

## En marcatge

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

Un botó fa dues files d'alçada (la cara i l'ombra) i una columna més d'amplada que la cara. `on_click:` és un gestor
d'una línia; sense aquesta línia, un clic sobre un fill amb `id` arriba a la meitat Python com a `on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## En Python

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

Un botó que executa una ordre en lloc d'emetre un clic la rep com a `command=`: una classe o una instància d'ordre,
demanada tal com la demanaria una tecla o una entrada del menú.

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `text` | `""` | El rètol, amb un tram `~A~` que marca la lletra que el prem. |
| `default` | `False` | Si Enter prem aquest botó des de qualsevol lloc del quadre de diàleg. Un per diàleg. |
| `command` | `None` | Una classe o una instància d'ordre que es demana en prémer-lo; `None` emet un clic en lloc d'això. |
| `flat` | `False` | Dibuixat sense l'ombra, amb la cara omplint el rectangle: un botó petit d'una fila al costat d'una línia. |
| `down` | `False` | Si es dibuixa premut: mantingut sota el ratolí o sota Space. |

## Esdeveniments i tecles

| Esdeveniment | Quan |
|---|---|
| `ClickEvent` (`on_click`) | Premut amb Enter, Space, el seu Alt+lletra o un clic, i no té `command` |

| Tecla | Què fa |
|---|---|
| Enter, Space | El prem; Space fa clic quan es deixa anar |
| Alt+lletra | Hi porta el teclat i el prem, des de qualsevol lloc del quadre de diàleg |
| Left, Up, Right, Down | Porta el teclat al botó veí de la fila |

El clic arriba quan es deixa anar el botó del ratolí damunt seu. La seva indicació emergent anomena les tecles que el
premen.

## Vegeu també

- [`Button` a la referència de la biblioteca](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Quadres de diàleg i controls](../09-dialogs-and-controls.md), [Esdeveniments, ordres i tecles](../05-events-commands-keys.md)
