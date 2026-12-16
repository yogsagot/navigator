<!-- source: 0c7682ce2495 -->
# OptionStrip

Unha fila das opcións dunha xanela, cada unha un rótulo curto entre corchetes, acendida mentres está activada e
alternada cun clic, como as do editor e as do visor no seu marco inferior: `═[↩]═[¶]═`. Cada elemento é unha orde:
se está acendido é a resposta de `checks` da orde, se está en gris a de `enables`, así que a barra e os menús nunca
poden discrepar.

![Unha xanela cunha barra de opcións no seu marco inferior, Wrap acendida e Hidden non](../../en/widgets/shots/option-strip.svg)

## En marcado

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

Os elementos son `OptionItem`, cuxos rótulos son invocables, así que se dan desde a metade escrita a man, despois do
construtor: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## En Python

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

A barra só pinta os seus elementos, nada entre eles, así que nun marco vese a propia liña do marco. Toma as cores
daquilo no que está; a folla de estilos da biblioteca non ten ningunha regra que distinga un elemento acendido do
resto, así que déalle unha alí onde estea:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (a tecla da xanela) e un clic en `[Wrap]` executan a mesma orde, e a barra acéndese coa mesma resposta; non
hai que dicirlle nada.

## Propiedades

| Propiedade | Por defecto | Que é |
|---|---|---|
| `items` | `()` | Os `OptionItem`, de esquerda a dereita. Substitúense, nunca se cambian no sitio. |
| `target` | `None` | De quen son as opcións: o widget desde o que parte a orde dun clic, e cuxos `checks` e `enables` responden. |
| `room` | `0` | As columnas dispoñibles; os elementos que o superarían quedan fóra, o último primeiro. |
| `used_width` | calculado | O que ocupan os elementos mostrados, para vincularlle `width`. |

Un `OptionItem(command, label, lit=None, tooltip=None)`:

| Campo | Que é |
|---|---|
| `command` | A orde que executa un clic, unha clase ou unha instancia. |
| `label` | Un invocable que dá o texto entre os corchetes; `""` deixa o elemento fóra polo de agora. |
| `lit` | Un invocable que substitúe os `checks` da orde: acendido para un valor en lugar dun interruptor. |
| `tooltip` | Un invocable que dá o que é o elemento; a tecla asignada á súa orde engádese despois. |

`option_label(word, (unicode, nerd), glyphs)` escolle un símbolo que poida debuxar o nivel de glifos do terminal, se
non a palabra. A parte `::item` admite os estados `:checked` (activado) e `:disabled` (a súa orde non se pode
executar).

## Vexa tamén

- [`OptionStrip` na referencia da biblioteca](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), en cuxo marco adoita estar
- [Eventos, ordes e teclas](../05-events-commands-keys.md) para `checks` e `enables`
