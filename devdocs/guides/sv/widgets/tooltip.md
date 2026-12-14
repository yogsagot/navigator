<!-- source: 9c2100ae9b4a -->
# Tooltip

Rutan som en widgets `tooltip` visas i: navkit visar en bredvid pekaren när musen har vilat på en widget som har ett,
och tar bort den vid nästa inmatning. Shift+F11 visar verktygstipset för det ställe där tangentbordet är, för en
terminal som inte rapporterar en vilande pekare och för den som inte sträcker sig efter musen. Du ger texten;
programmet gör rutan.

![En dialogruta där den andra kryssrutan har fokus, med dess verktygstips visat under den](../../en/widgets/shots/tooltip.svg)

## I märkspråket

`tooltip` är en egenskap hos varje widget, så det är en rad var widgeten än deklareras:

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

Ett kluster tar ett verktygstips per post (`tooltips`); en post utan ett visar klustrets eget `tooltip`. En widget
utan verktygstips visar vad den närmaste förfadern som har ett säger.

## I Python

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

Bilden är Shift+F11 nedtryckt på den andra kryssrutan: `app.show_focus_tooltip()` gör detsamma från kod. En widget
som ritar flera saker svarar efter plats genom att åsidosätta `tooltip_at(x, y)`, och säger var tangentbordet är bland
dem med `tooltip_anchor()`:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Tangenter i ett verktygstips

En vanlig sträng visas som den är, tilder och allt, så en sökväg behöver aldrig skyddas. För att skilja ut en tangent
i verktygstipsets färg `key`, bygg texten med `with_keys`, som gör den till `Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Egenskaper

| På varje widget | Vad det är |
|---|---|
| `tooltip` | Vad musen vilande på den visar; `""` för inget. |
| `tooltip_passes` | Om den, utan ett eget, låter sina förfäder svara. `False` på en listas rullningslist. |
| `tooltip_at(x, y)` | Verktygstipset vid en punkt i dess egna koordinater: `tooltip`, om den inte åsidosätts. |
| `tooltip_anchor()` | Var tangentbordet är i den, för Shift+F11: textmarkören, annars hörnet. |

| På programmet | Vad det är |
|---|---|
| `tooltip_delay` | Millisekunder som pekaren vilar innan rutan visas. |
| `show_focus_tooltip()` | Visar tangentbordets verktygstips nu; `False` där det inte finns något. |

Själva widgeten `Tooltip` har `text` (en rad per `\n`) och `anchor`, pekarens cell. Den placerar sig en cell under
och till höger om ankaret, eller till vänster om det eller ovanför där den annars skulle gå över kanten, och
radbryter rader som är bredare än skärmen. Dess del `::key` färgar tangenter som nämns i `Markup`.

## Se även

- [`Tooltip` i biblioteksreferensen](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), en ruta som försvinner av sig själv
- [Widget](widget.md), där `tooltip` deklareras
