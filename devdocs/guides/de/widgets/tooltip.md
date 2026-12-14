<!-- source: 9c2100ae9b4a -->
# Tooltip

Das Feld, in dem der `tooltip` eines Widgets gezeigt wird: navkit zeigt eines neben dem Mauszeiger an, wenn die Maus
auf einem Widget geruht hat, das einen hat, und entfernt es bei der nächsten Eingabe. Shift+F11 zeigt den Tooltip der
Stelle, an der die Tastatur steht, für ein Terminal, das keinen ruhenden Mauszeiger meldet, und für alle, die nicht
zur Maus greifen. Sie geben den Text an; die Anwendung baut das Feld.

![Ein Dialog, dessen zweites Kontrollkästchen den Fokus hat, sein Tooltip darunter angezeigt](../../en/widgets/shots/tooltip.svg)

## In Markup

`tooltip` ist eine Eigenschaft jedes Widgets, also eine Zeile, wo immer das Widget deklariert ist:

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

Ein Cluster nimmt einen Tooltip je Eintrag (`tooltips`); ein Eintrag ohne eigenen zeigt den `tooltip` des Clusters.
Ein Widget ohne Tooltip zeigt, was der nächste Vorfahre sagt, der einen hat.

## In Python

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

Das Bild zeigt Shift+F11, auf dem zweiten Kontrollkästchen gedrückt: `app.show_focus_tooltip()` tut dasselbe aus dem
Code. Ein Widget, das mehrere Dinge zeichnet, antwortet je nach Stelle, indem es `tooltip_at(x, y)` überschreibt,
und gibt mit `tooltip_anchor()` an, wo unter ihnen die Tastatur steht:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Tasten in einem Tooltip

Ein einfacher String wird so gezeigt, wie er ist, Tilden und alles, sodass ein Pfad nie maskiert werden muss. Um eine
Taste in der Farbe `key` des Tooltips abzuheben, bauen Sie den Text mit `with_keys`, das ihn zu `Markup` macht:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Eigenschaften

| Auf jedem Widget | Bedeutung |
|---|---|
| `tooltip` | Was die auf ihm ruhende Maus zeigt; `""` für keinen. |
| `tooltip_passes` | Ob es, ohne eigenen, seine Vorfahren antworten lässt. `False` auf der Bildlaufleiste einer Liste. |
| `tooltip_at(x, y)` | Der Tooltip an einem Punkt in seinen eigenen Koordinaten: `tooltip`, sofern nicht überschrieben. |
| `tooltip_anchor()` | Wo in ihm die Tastatur steht, für Shift+F11: die Schreibmarke, sonst die Ecke. |

| Auf der Anwendung | Bedeutung |
|---|---|
| `tooltip_delay` | Millisekunden, die der Mauszeiger ruht, bevor das Feld erscheint. |
| `show_focus_tooltip()` | Zeigt den Tooltip der Tastatur sofort; `False`, wo es keinen gibt. |

Das Widget `Tooltip` selbst hat `text` (eine Zeile je `\n`) und `anchor`, die Zelle des Mauszeigers. Es platziert
sich eine Zelle unterhalb und rechts des Ankers, oder links bzw. oberhalb davon, wo es über den Rand ragen würde, und
bricht Zeilen um, die breiter als der Bildschirm sind. Sein Teil `::key` färbt in `Markup` genannte Tasten ein.

## Siehe auch

- [`Tooltip` in der Bibliotheksreferenz](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), ein Feld, das von selbst verschwindet
- [Widget](widget.md), wo `tooltip` deklariert ist
