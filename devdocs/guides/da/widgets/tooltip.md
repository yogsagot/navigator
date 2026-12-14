<!-- source: 9c2100ae9b4a -->
# Tooltip

Boksen, som en widgets `tooltip` vises i: navkit sætter en op ved siden af musemarkøren, når musen har hvilet på en
widget, der har et, og fjerner den ved næste input. Shift+F11 viser tooltippet for det sted, hvor tastaturet er, til
en terminal, der ikke melder om en hvilende musemarkør, og til den, der ikke griber efter musen. Du giver teksten;
programmet laver boksen.

![En dialogboks med fokus på dens andet afkrydsningsfelt og dets tooltip vist under det](../../en/widgets/shots/tooltip.svg)

## I markup

`tooltip` er en egenskab på enhver widget, så det er én linje, hvor widgetten end erklæres:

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

En cluster tager ét tooltip pr. element (`tooltips`); et element uden et viser clusterens eget `tooltip`. En widget
uden tooltip viser, hvad den nærmeste forfader, der har et, siger.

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

Billedet er Shift+F11 trykket på det andet afkrydsningsfelt: `app.show_focus_tooltip()` gør det samme fra kode. En
widget, der tegner flere ting, svarer efter sted ved at tilsidesætte `tooltip_at(x, y)` og siger med
`tooltip_anchor()`, hvor tastaturet er blandt dem:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Taster i et tooltip

En almindelig streng vises, som den er, tilder og det hele, så en sti aldrig behøver escaping. For at fremhæve en tast
i tooltippets `key`-farve bygger du teksten med `with_keys`, som gør den til `Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Egenskaber

| På enhver widget | Hvad det er |
|---|---|
| `tooltip` | Hvad musen, der hviler på den, viser; `""` for intet. |
| `tooltip_passes` | Om den, uden sit eget, lader sine forfædre svare. `False` på en listes rullebjælke. |
| `tooltip_at(x, y)` | Tooltippet i et punkt i dens egne koordinater: `tooltip`, medmindre den er tilsidesat. |
| `tooltip_anchor()` | Hvor tastaturet er i den, til Shift+F11: caret'en, ellers hjørnet. |

| På applikationen | Hvad det er |
|---|---|
| `tooltip_delay` | Millisekunder, musemarkøren hviler, før boksen vises. |
| `show_focus_tooltip()` | Viser tastaturets tooltip nu; `False`, hvor der ikke er noget. |

Selve `Tooltip`-widgetten har `text` (en linje pr. `\n`) og `anchor`, musemarkørens celle. Den placerer sig en celle
under og til højre for ankeret, eller til venstre for det eller over det, hvor den ellers ville gå ud over kanten, og
ombryder linjer, der er bredere end skærmen. Dens `::key`-del farver taster, der er navngivet i `Markup`.

## Se også

- [`Tooltip` i biblioteksreferencen](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), en boks, der forsvinder af sig selv
- [Widget](widget.md), hvor `tooltip` er erklæret
