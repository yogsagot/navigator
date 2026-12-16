<!-- source: bb334b16b18d -->
# Control

A base de todo aquilo ao que unha caixa de diálogo pode levar o teclado: a vista enfocable de Turbo Vision. Un
`Control` é un [Widget](widget.md) que toma o foco salvo que estea desactivado, responde á súa letra `~X~` e toma as
propiedades que declara como argumentos por palabra clave do construtor. Derive del unha subclase para un control que
a biblioteca non teña.

![Unha caixa de diálogo cun selector de cantidade, construído sobre Control, e un botón OK](../../en/widgets/shots/control.svg)

## En marcado

A metade de marcado dun control declara o que contén; como se pinta e que fan as teclas correspóndelle á metade
escrita a man (`stepper.py` xunto a `stepper.nml`):

```nml
from navml.widgets.dialog.control import Control

#: A number changed with the arrows, between two bounds.
Stepper(Control):
    class default_height: 1

    #: The caption, with its ~letter~.
    property text: ""
    property value: 1
    property minimum: 0
    property maximum: 99
```

Colocado nunha caixa de diálogo compórtase coma calquera control: `Stepper:` con `text: "~Q~uantity"` e `value: 3`,
e a orde de Tab da caixa de diálogo, a súa letra e `disabled` funcionan de inmediato.

## En Python

<!-- shot: 40x10 -->
```python
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.control import Control
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import draw_caption


class Stepper(Control):
    """A number changed with the arrows, between two bounds."""

    text: str = reactive("")
    value: int = reactive(1)
    minimum: int = reactive(0)
    maximum: int = reactive(99)

    parts = ("shortcut", "value")
    default_height = 1

    def render(self, surface: Surface) -> None:
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        used = draw_caption(surface, 0, 0, self.text, self.style, self.part_style("shortcut"))
        surface.draw_text(used + 1, 0, f" ◄ {self.value:>2} ► ", self.part_style("value"))

    async def on_key(self, event: KeyEvent) -> bool:
        if self.inert:
            return False
        if event.key in ("left", "-"):
            self.value = max(self.minimum, self.value - 1)
        elif event.key in ("right", "plus"):
            self.value = min(self.maximum, self.value + 1)
        else:
            return False
        return True


def example() -> Dialog:
    dialog = Dialog(title="Order", buttons="none", modal_width=34, modal_height=8)
    Stepper(parent=dialog, x=3, y=2, width=24, text="~Q~uantity", value=3, maximum=10)
    Button("~O~K", parent=dialog, x=11, y=4, width=10, height=2, default=True)
    return dialog
```

`take_declared` é o que fai que `Stepper(value=3)` funcione: cada valor reactivo que declara a clase é un argumento
por palabra clave. O primeiro control da caixa de diálogo toma o teclado, polo que a imaxe mostra o selector co foco.

Unha folla de estilos dálle estilo polo nome da súa clase, as súas partes e os seus estados (as variables propias do
tema manteñen o aspecto da caixa de diálogo):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## O que engade a Widget

| Nome | Que é |
|---|---|
| `accepts_focus` | Atributo de clase: se tomaría o teclado estando activado. `False` nun [Label](label.md). |
| `disabled` | Sácao da orde de Tab e ponno en gris; `inert` é verdadeiro mentres el ou un antecesor estea desactivado. |
| `can_focus` | Vinculado a `accepts_focus and not inert`: léao, non lle asigne valor. |
| `key` | O que edita, polo nome, para unha páxina que enche e recolle os seus controis por el. |
| `shortcut` | Calculado: a `~letter~` do seu `text`, en minúscula, ou `""`. |
| `shortcut_match(letter)` | Se a letra lle chega agora. |
| `activate(letter)` | O que fai a letra: darlle o foco, salvo que unha subclase diga máis (un botón prémese). |
| `on_mouse_click` | Dálle o foco cunha pulsación do botón esquerdo e non reclama nada: chámeo primeiro desde unha sobrescritura. |

`parse_shortcut("~O~K")` dá `("OK", 0, "o")`; `shortcut_runs` e `draw_caption` pintan un rótulo coa súa letra
resaltada nunha soa chamada.

## Vexa tamén

- [`Control` na referencia da biblioteca](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), o control que hai detrás das caixas de verificación e dos botóns de opción
- [Widget](widget.md) e [Caixas de diálogo e controis](../09-dialogs-and-controls.md)
