<!-- source: a743ccc0260b -->
# Modal

Unha caixa fixa, centrada e con marco que retén toda a entrada ata que se pecha: o marco, o título e a icona de
peche que ten todo [Dialog](dialog.md), sen os botóns nin a resposta. Úsea para unha caixa que mostra algo e que
retira o código, como un «agarde, por favor»; use un `Dialog` para todo o que pregunte.

![Unha caixa modal que di que está a ler un directorio](../../en/widgets/shots/modal.svg)

## En marcado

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

O tamaño está vinculado a `modal_width` e `modal_height`, e a caixa céntrase: asigne eses, nunca `width` e `height`,
ou a caixa estírase a toda a pantalla ao mostrala.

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

Unha caixa modal non ten `execute()`: póñaa con `overlay()` da aplicación e retírea con `close()`. Mentres está
aberta, as teclas e os clics fóra dela non chegan a nada, e o foco volve a onde estaba cando se pecha.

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

## Propiedades

| Propiedade | Por defecto | Que é |
|---|---|---|
| `title` | `""` | Centrado no bordo superior, cun espazo a cada lado. |
| `modal_width`, `modal_height` | `50`, `10` | O tamaño que pide; queda centrada. |
| `closable` | `True` | Se se pinta a esquina `[■]` e un clic nela pecha a caixa. |
| `first_focus` | `None` | O control ao que vai primeiro o teclado, ou o primeiro na orde de tabulación. |
| `help_topic` | `""` | O que mostra F1 mentres o teclado está aquí dentro. |

Propiedades de estilo: `border` (`double` por defecto) e as partes `::title` e `::icon`. Unha caixa modal proxecta
sombra.

## Teclas

| Tecla | Que fai |
|---|---|
| Alt+letra | Activa o control cuxo rótulo marca esa letra con `~` |

Tab e Esc son cousa dun [Dialog](dialog.md); unha caixa modal simple déixallas aos seus controis.

## Vexa tamén

- [`Modal` na referencia da biblioteca](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Caixas de diálogo e controis](../09-dialogs-and-controls.md)
