<!-- source: 0c7682ce2495 -->
# OptionStrip

Uma fileira de opções de uma janela, cada uma um rótulo curto entre colchetes, aceso enquanto está ligado e alternado
por um clique, como as do editor e do visualizador em sua moldura de baixo: `═[↩]═[¶]═`. Cada item é um comando: se ele
está aceso é a resposta de `checks` do comando, se está acinzentado, a de `enables`, então a faixa e os menus nunca
podem discordar.

![Uma janela com uma faixa de opções em sua moldura de baixo, Wrap aceso e Hidden não](../../en/widgets/shots/option-strip.svg)

## Na marcação

```nml
from navml.widgets.option_strip import OptionStrip
from navml.widgets.window import Window

#: A window with its options on the bottom frame, right-aligned.
NotesWindow(Window):
    title: "Notes"

    OptionStrip:
        id: options
        target: root
        room: max(0, parent.width - 6)
        width: self.used_width
        height: 1
        anchors:
            right: 3
            bottom: 0
```

Os itens são `OptionItem`s, cujos rótulos são chamáveis, então eles são dados pela metade escrita à mão, depois do
construtor: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## Em Python

<!-- shot: 40x9 -->
```python
from navkit.commands import Command
from navkit.reactive import bind, reactive
from navml.widgets.option_strip import OptionItem, OptionStrip
from navml.widgets.window import Window


class ToggleWrap(Command):
    title = "Wrap lines"


class ToggleHidden(Command):
    title = "Show hidden characters"


class Notes(Window):
    keys = {"ctrl+w": ToggleWrap}

    wrap: bool = reactive(True)
    hidden: bool = reactive(False)

    def checks(self, command):
        if isinstance(command, ToggleWrap):
            return self.wrap
        if isinstance(command, ToggleHidden):
            return self.hidden
        return super().checks(command)

    async def on_toggle_wrap(self, command) -> bool:
        self.wrap = not self.wrap
        return True

    async def on_toggle_hidden(self, command) -> bool:
        self.hidden = not self.hidden
        return True


def example() -> Notes:
    notes = Notes(title="Notes", x=2, y=1, width=36, height=7)
    strip = OptionStrip(parent=notes)
    strip.target = notes
    strip.items = (
        OptionItem(ToggleWrap, lambda: "Wrap", tooltip=lambda: "Wrap long lines"),
        OptionItem(ToggleHidden, lambda: "Hidden", tooltip=lambda: "Show tabs and line ends"),
    )
    strip.room = bind(lambda s: max(0, s.parent.width - 6))
    strip.width = bind(lambda s: s.used_width)
    strip.height = 1
    strip.x = bind(lambda s: s.parent.width - s.width - 3)
    strip.y = bind(lambda s: s.parent.height - 1)
    return notes
```

A faixa desenha só seus itens, nada entre eles, então numa moldura a própria linha da moldura aparece por baixo. Ela
toma as cores daquilo em que está; a folha de estilos da biblioteca não tem regra que distinga um item aceso dos
outros, então dê uma a ela onde ela estiver:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (a tecla da janela) e um clique em `[Wrap]` executam o mesmo comando, e a faixa acende pela mesma resposta;
nada precisa avisá-la.

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `items` | `()` | Os `OptionItem`s, da esquerda para a direita. Substituídos, nunca alterados no lugar. |
| `target` | `None` | De quem são as opções: o widget a partir do qual o comando de um clique começa, e cujos `checks` e `enables` respondem. |
| `room` | `0` | As colunas disponíveis; os itens que passariam delas ficam de fora, o último primeiro. |
| `used_width` | computado | O que os itens mostrados ocupam, para `width` ser vinculado a isso. |

Um `OptionItem(command, label, lit=None, tooltip=None)`:

| Campo | O que é |
|---|---|
| `command` | O comando que um clique executa, uma classe ou uma instância. |
| `label` | Um chamável que dá o texto entre os colchetes; `""` deixa o item de fora por enquanto. |
| `lit` | Um chamável que substitui o `checks` do comando: aceso para um valor, e não para um interruptor. |
| `tooltip` | Um chamável que diz o que o item é; a tecla vinculada ao seu comando é acrescentada depois. |

`option_label(word, (unicode, nerd), glyphs)` escolhe um símbolo que o nível de glifos do terminal consegue desenhar,
senão a palavra. A parte `::item` aceita os estados `:checked` (ligado) e `:disabled` (seu comando não pode ser
executado).

## Veja também

- [`OptionStrip` na referência da biblioteca](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), em cuja moldura ela normalmente fica
- [Eventos, comandos e teclas](../05-events-commands-keys.md) para `checks` e `enables`
