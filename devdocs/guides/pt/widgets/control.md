<!-- source: bb334b16b18d -->
# Control

A base de tudo em que uma caixa de diálogo pode pôr o teclado: a view focável do Turbo Vision. Um `Control` é um
[Widget](widget.md) que recebe o foco a menos que esteja desativado, responde à sua letra `~X~` e recebe as suas
propriedades declaradas como argumentos nomeados do construtor. Crie uma subclasse dele para um controle que a
biblioteca não tem.

![Uma caixa de diálogo com um seletor de quantidade, construído sobre Control, e um botão OK](../../en/widgets/shots/control.svg)

## Na marcação

A metade em marcação de um controle declara o que ele guarda; como ele se desenha e o que as teclas fazem é com a
metade escrita à mão (`stepper.py` ao lado de `stepper.nml`):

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

Colocado em uma caixa de diálogo, ele é como qualquer controle: `Stepper:` com `text: "~Q~uantity"`, `value: 3`, e a
ordem de Tab da caixa, a sua letra e `disabled` funcionam de imediato.

## Em Python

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

`take_declared` é o que faz `Stepper(value=3)` funcionar: todo valor reativo que a classe declara é um argumento
nomeado. O primeiro controle da caixa de diálogo recebe o teclado, por isso a imagem mostra o seletor com o foco.

Uma folha de estilos o estiliza pelo nome da classe, pelas suas partes e estados (as próprias variáveis do tema o
mantêm com a aparência da caixa de diálogo):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## O que ele acrescenta a Widget

| Nome | O que é |
|---|---|
| `accepts_focus` | Atributo de classe: se ele receberia o teclado caso estivesse ativado. `False` para um [Label](label.md). |
| `disabled` | Tira-o da ordem de Tab e o deixa acinzentado; `inert` é verdadeiro enquanto ele ou um ancestral estiver desativado. |
| `can_focus` | Vinculado a `accepts_focus and not inert`: leia-o, não o atribua. |
| `key` | O que ele edita, por nome, para uma página que preenche e recolhe os seus controles por ele. |
| `shortcut` | Computado: a `~letra~` do seu `text`, em minúscula, ou `""`. |
| `shortcut_match(letter)` | Se a letra chega a ele agora. |
| `activate(letter)` | O que a letra faz: dar o foco, a menos que uma subclasse diga mais (um botão é pressionado). |
| `on_mouse_click` | Dá o foco com um clique esquerdo e não reivindica nada: chame-o primeiro a partir de uma sobrescrita. |

`parse_shortcut("~O~K")` dá `("OK", 0, "o")`; `shortcut_runs` e `draw_caption` desenham uma legenda com a sua letra
destacada em uma só chamada.

## Veja também

- [`Control` na referência da biblioteca](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), o controle por trás das caixas de seleção e dos botões de opção
- [Widget](widget.md), e [Caixas de diálogo e controles](../09-dialogs-and-controls.md)
