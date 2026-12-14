<!-- source: a743ccc0260b -->
# Modal

Una caixa fixa, centrada i amb marc que reté tota l'entrada fins que es tanca: el marc, el títol i la icona de
tancament que té tot [Dialog](dialog.md), sense els botons ni la resposta. Feu-la servir per a una caixa que mostra
alguna cosa i que el codi retira, com ara un «espereu»; feu servir un `Dialog` per a tot allò que pregunta.

![Una caixa modal que diu que està llegint un directori](../../en/widgets/shots/modal.svg)

## En marcatge

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

La mida està vinculada a `modal_width` i `modal_height`, i la caixa queda centrada: assigneu aquestes, mai `width` ni
`height`, o la caixa s'estira a tota la pantalla quan es mostra.

## En Python

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Una caixa modal no té `execute()`: mostreu-la amb l'`overlay()` de l'aplicació i retireu-la amb `close()`. Mentre
és a la pantalla, les tecles i els clics de fora no arriben enlloc, i quan es tanca el focus torna on era.

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `title` | `""` | Centrat a la vora superior, amb un espai a cada costat. |
| `modal_width`, `modal_height` | `50`, `10` | La mida que demana; queda centrada. |
| `closable` | `True` | Si es pinta la cantonada `[■]` i un clic sobre ella tanca la caixa. |
| `first_focus` | `None` | El control al qual va primer el teclat, o el primer de l'ordre de tabulació. |
| `help_topic` | `""` | El que mostra F1 mentre el teclat és aquí dins. |

Propietats d'estil: `border` (`double` per defecte) i les parts `::title` i `::icon`. Una caixa modal fa ombra.

## Tecles

| Tecla | Què fa |
|---|---|
| Alt+lletra | Activa el control el rètol del qual marca aquesta lletra amb `~` |

Tab i Esc són cosa d'un [Dialog](dialog.md); una caixa modal sola els deixa als seus controls.

## Vegeu també

- [`Modal` a la referència de la biblioteca](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Quadres de diàleg i controls](../09-dialogs-and-controls.md)
