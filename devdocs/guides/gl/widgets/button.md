<!-- source: c05477d6bb32 -->
# Button

Unha caixa que se preme, cun rótulo centrado e unha sombra de medio bloque: o `TButton` de Turbo Vision tal como o
debuxa DOS Navigator. `►` e `◄` marcan o botón que premería Enter. Ao premelo, pide a súa `command` ou emite un clic.

![Unha caixa de diálogo cun botón Browse ao carón dun campo, enriba de OK e Cancel](../../en/widgets/shots/button.svg)

## En marcado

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

Un botón ten dúas filas de alto (a súa cara e a súa sombra) e unha columna máis de largo ca a súa cara. `on_click:` é
un manexador dunha liña; sen esa liña, un clic nun fillo con `id` chega á metade en Python como `on_<id>_click`:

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

Un botón que executa unha orde en vez de emitir un clic recíbea como `command=`: unha clase ou instancia de orde,
pedida tal como a pediría unha tecla ou unha entrada do menú.

## Propiedades

| Propiedade | Por defecto | Que é |
|---|---|---|
| `text` | `""` | O rótulo, cun tramo `~A~` que marca a letra que o preme. |
| `default` | `False` | Se Enter preme este botón desde calquera parte da caixa de diálogo. Un por caixa de diálogo. |
| `command` | `None` | Unha clase ou instancia de orde que pedir ao premelo; `None` emite un clic no seu lugar. |
| `flat` | `False` | Debuxado sen a sombra, coa cara enchendo o rectángulo: un botón pequeno dunha fila ao carón dunha liña. |
| `down` | `False` | Se se debuxa premido: mantido baixo o rato ou baixo Space. |

## Eventos e teclas

| Evento | Cando |
|---|---|
| `ClickEvent` (`on_click`) | Premido con Enter, Space, a súa Alt+letra ou un clic, e non ten `command` |

| Tecla | Que fai |
|---|---|
| Enter, Space | Prémeo; Space fai clic ao soltala |
| Alt+letra | Toma o teclado e preme, desde calquera parte da caixa de diálogo |
| Left, Up, Right, Down | Pasa o teclado ao botón veciño da fila |

O clic prodúcese cando se solta o botón do rato enriba del. A súa axuda emerxente nomea as teclas que o premen.

## Vexa tamén

- [`Button` na referencia da biblioteca](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Caixas de diálogo e controis](../09-dialogs-and-controls.md), [Eventos, ordes e teclas](../05-events-commands-keys.md)
