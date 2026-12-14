<!-- source: 0c7682ce2495 -->
# OptionStrip

Una fila d'opcions d'una finestra, cadascuna una etiqueta curta entre claudàtors, il·luminada mentre està activada i
commutada amb un clic, com les de l'editor i el visualitzador al seu marc inferior: `═[↩]═[¶]═`. Cada element és una
ordre: si està il·luminat és la resposta de `checks` de l'ordre, si està desactivat (en gris), la d'`enables`, de
manera que la franja i els menús no poden discrepar mai.

![Una finestra amb una franja d'opcions al marc inferior, Wrap il·luminada i Hidden no](../../en/widgets/shots/option-strip.svg)

## En marcatge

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

Els elements són `OptionItem`, les etiquetes dels quals són invocables, així que es donen des de la meitat escrita a
mà, després del constructor: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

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

La franja només pinta els seus elements, res entre ells, de manera que sobre un marc s'hi veu la línia del mateix marc.
Pren els colors d'allò on és; el full d'estils de la biblioteca no té cap regla que distingeixi un element il·luminat
de la resta, així que doneu-n'hi una allà on és:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (la tecla de la finestra) i un clic a `[Wrap]` executen la mateixa ordre, i la franja s'il·lumina a partir de
la mateixa resposta; no cal avisar-la de res.

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `items` | `()` | Els `OptionItem`, d'esquerra a dreta. Se substitueixen, mai no es canvien al seu lloc. |
| `target` | `None` | De qui són les opcions: el giny des d'on comença l'ordre d'un clic, i el `checks` i l'`enables` del qual responen. |
| `room` | `0` | Les columnes disponibles; els elements que les sobrepassarien es deixen fora, començant per l'últim. |
| `used_width` | calculat | El que ocupen els elements mostrats, perquè `width` s'hi vinculi. |

Un `OptionItem(command, label, lit=None, tooltip=None)`:

| Camp | Què és |
|---|---|
| `command` | L'ordre que executa un clic, una classe o una instància. |
| `label` | Un invocable que dona el text entre els claudàtors; `""` deixa l'element fora de moment. |
| `lit` | Un invocable que substitueix el `checks` de l'ordre: il·luminat per a un valor en lloc d'un interruptor. |
| `tooltip` | Un invocable que diu què és l'element; s'hi afegeix al darrere la tecla assignada a la seva ordre. |

`option_label(word, (unicode, nerd), glyphs)` tria un símbol que el nivell de glifs del terminal pot dibuixar, o si no,
la paraula. La part `::item` pren els estats `:checked` (activat) i `:disabled` (la seva ordre no es pot executar).

## Vegeu també

- [`OptionStrip` a la referència de la biblioteca](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), al marc de la qual sol estar
- [Esdeveniments, ordres i tecles](../05-events-commands-keys.md) per a `checks` i `enables`
