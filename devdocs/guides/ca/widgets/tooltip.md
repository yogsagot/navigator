<!-- source: 9c2100ae9b4a -->
# Tooltip

El quadre on es mostra el `tooltip` d'un giny: navkit en posa un al costat del punter quan el ratolí ha reposat sobre
un giny que en té, i el treu amb la següent entrada. Shift+F11 mostra la indicació emergent d'allà on és el teclat,
per a un terminal que no informa d'un punter en repòs i per a qui no fa servir el ratolí. Vosaltres doneu el text;
l'aplicació fa el quadre.

![Un quadre de diàleg amb la segona casella de selecció amb el focus i la seva indicació emergent mostrada a sota](../../en/widgets/shots/tooltip.svg)

## En marcatge

`tooltip` és una propietat de tots els ginys, de manera que és una sola línia allà on es declari el giny:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

Un cluster pren una indicació emergent per element (`tooltips`); un element sense la seva mostra el `tooltip` propi
del cluster. Un giny sense indicació emergent mostra el que diu l'avantpassat més proper que en té.

## En Python

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

La imatge és Shift+F11 premut sobre la segona casella de selecció: `app.show_focus_tooltip()` fa el mateix des del
codi. Un giny que pinta diverses coses respon segons el lloc, sobreescrivint `tooltip_at(x, y)`, i diu on és el
teclat entre elles amb `tooltip_anchor()`:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Tecles en una indicació emergent

Una cadena simple es mostra tal com és, amb titlles i tot, de manera que un camí no necessita mai caràcters
d'escapament. Per destacar una tecla amb el color `key` de la indicació emergent, construïu el text amb `with_keys`,
que el converteix en `Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Propietats

| A qualsevol giny | Què és |
|---|---|
| `tooltip` | El que mostra el ratolí quan hi reposa; `""` per a res. |
| `tooltip_passes` | Si, quan no en té cap de pròpia, deixa respondre els seus avantpassats. `False` a la barra de desplaçament d'una llista. |
| `tooltip_at(x, y)` | La indicació emergent en un punt, en les seves pròpies coordenades: `tooltip`, tret que se sobreescrigui. |
| `tooltip_anchor()` | On és el teclat dins seu, per a Shift+F11: el cursor de text, si no, la cantonada. |

| A l'aplicació | Què és |
|---|---|
| `tooltip_delay` | Mil·lisegons que el punter reposa abans que es mostri el quadre. |
| `show_focus_tooltip()` | Mostra ara la indicació emergent del teclat; `False` allà on no n'hi ha. |

El giny `Tooltip` mateix té `text` (una línia per cada `\n`) i `anchor`, la cel·la del punter. Es col·loca una cel·la
per sota i a la dreta de l'àncora, o a l'esquerra o per sobre quan sortiria de la vora, i parteix les línies més
amples que la pantalla. La seva part `::key` acoloreix les tecles anomenades a `Markup`.

## Vegeu també

- [`Tooltip` a la referència de la biblioteca](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), un quadre que se'n va tot sol
- [Widget](widget.md), on es declara `tooltip`
