<!-- source: 0c7682ce2495 -->
# OptionStrip

Una fila con las opciones de una ventana, cada una una etiqueta corta entre corchetes, iluminada mientras está activa
y conmutada con un clic, como las del editor y el visor en su marco inferior: `═[↩]═[¶]═`. Cada elemento es un
comando: si está iluminado es la respuesta de `checks` del comando, y si está atenuado, la de su `enables`, de modo
que la tira y los menús nunca pueden discrepar.

![Una ventana con una tira de opciones en su marco inferior, Wrap iluminada y Hidden no](../../en/widgets/shots/option-strip.svg)

## En el marcado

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

Los elementos son `OptionItem`, cuyas etiquetas son invocables, así que se dan desde la mitad escrita a mano, después
del constructor: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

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

La tira pinta solo sus elementos, nada entre ellos, así que sobre un marco se ve la propia línea del marco. Toma los
colores de aquello en lo que está; la hoja de estilos de la biblioteca no tiene ninguna regla que distinga un elemento
iluminado de los demás, así que dele una allí donde esté:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (la tecla de la ventana) y un clic en `[Wrap]` ejecutan el mismo comando, y la tira se ilumina según la misma
respuesta; nada tiene que avisarla.

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `items` | `()` | Los `OptionItem`, de izquierda a derecha. Se reemplazan, nunca se cambian en su sitio. |
| `target` | `None` | De quién son las opciones: el widget desde el que parte el comando de un clic, y cuyos `checks` y `enables` responden. |
| `room` | `0` | Las columnas que hay; los elementos que lo sobrepasarían se omiten, empezando por el último. |
| `used_width` | calculado | Lo que ocupan los elementos mostrados, para enlazar `width` a ello. |

Un `OptionItem(command, label, lit=None, tooltip=None)`:

| Campo | Qué es |
|---|---|
| `command` | El comando que ejecuta un clic, una clase o una instancia. |
| `label` | Un invocable que da el texto entre los corchetes; `""` omite el elemento por ahora. |
| `lit` | Un invocable que sustituye a los `checks` del comando: iluminado según un valor y no según un interruptor. |
| `tooltip` | Un invocable que dice qué es el elemento; detrás se añade la tecla asignada a su comando. |

`option_label(word, (unicode, nerd), glyphs)` elige un símbolo que el nivel de glifos del terminal pueda dibujar o,
si no, la palabra. La parte `::item` admite los estados `:checked` (activo) y `:disabled` (su comando no puede
ejecutarse).

## Véase también

- [`OptionStrip` en la referencia de la biblioteca](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), en cuyo marco suele estar
- [Eventos, comandos y teclas](../05-events-commands-keys.md) para `checks` y `enables`
