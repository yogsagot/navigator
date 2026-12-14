<!-- source: 9c2100ae9b4a -->
# Tooltip

Het vak waarin de `tooltip` van een widget wordt getoond: navkit zet er een naast de muisaanwijzer neer wanneer de muis heeft stilgestaan op een widget die er een heeft, en haalt het weg bij de volgende invoer. Shift+F11 toont de tooltip van de plek waar het toetsenbord is, voor een terminal die geen stilstaande muisaanwijzer meldt en voor wie niet naar de muis grijpt. U geeft de tekst; de applicatie maakt het vak.

![Een dialoogvenster met de focus op het tweede selectievakje, de tooltip ervan eronder getoond](../../en/widgets/shots/tooltip.svg)

## In opmaak

`tooltip` is een eigenschap van elke widget, dus het is één regel waar de widget ook wordt gedeclareerd:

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

Een cluster neemt één tooltip per item (`tooltips`); een item zonder tooltip toont de eigen `tooltip` van de cluster. Een widget zonder tooltip toont wat de dichtstbijzijnde voorouder die er een heeft zegt.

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

De afbeelding is Shift+F11, ingedrukt op het tweede selectievakje: `app.show_focus_tooltip()` doet hetzelfde vanuit code. Een widget die meerdere dingen tekent antwoordt per plek, door `tooltip_at(x, y)` te overschrijven, en zegt met `tooltip_anchor()` waar het toetsenbord daartussen is:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Toetsen in een tooltip

Een gewone string wordt getoond zoals hij is, tildes en al, zodat een pad nooit escaping nodig heeft. Om een toets af te zetten in de kleur `key` van de tooltip, bouwt u de tekst met `with_keys`, wat er `Markup` van maakt:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Eigenschappen

| Op elke widget | Wat het is |
|---|---|
| `tooltip` | Wat de muis die erop rust toont; `""` voor geen. |
| `tooltip_passes` | Of hij, zonder eigen tooltip, zijn voorouders laat antwoorden. `False` op de schuifbalk van een lijst. |
| `tooltip_at(x, y)` | De tooltip op een punt in zijn eigen coördinaten: `tooltip`, tenzij overschreven. |
| `tooltip_anchor()` | Waar het toetsenbord erin is, voor Shift+F11: de invoerpositie, anders de hoek. |

| Op de applicatie | Wat het is |
|---|---|
| `tooltip_delay` | Milliseconden die de muisaanwijzer stilstaat voordat het vak verschijnt. |
| `show_focus_tooltip()` | Toont nu de tooltip van het toetsenbord; `False` waar er geen is. |

De widget `Tooltip` zelf heeft `text` (een regel per `\n`) en `anchor`, de cel van de muisaanwijzer. Hij plaatst zichzelf een cel onder en rechts van het anker, of links of erboven waar hij anders over de rand zou gaan, en breekt regels af die breder zijn dan het scherm. Zijn deel `::key` kleurt toetsen die in `Markup` worden genoemd.

## Zie ook

- [`Tooltip` in de bibliotheekreferentie](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), een vak dat vanzelf verdwijnt
- [Widget](widget.md), waar `tooltip` wordt gedeclareerd
