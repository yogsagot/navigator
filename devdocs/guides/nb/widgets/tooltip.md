<!-- source: 9c2100ae9b4a -->
# Tooltip

Boksen en widgets `tooltip` vises i: navkit setter opp en ved siden av pekeren når musen har hvilt på en widget som
har et, og tar den bort ved neste inndata. Shift+F11 viser verktøytipset der tastaturet er, for en terminal som ikke
rapporterer en hvilende peker, og for den som ikke strekker seg etter musen. Du gir teksten; programmet lager boksen.

![En dialogboks med den andre avmerkingsboksen i fokus og verktøytipset vist under den](../../en/widgets/shots/tooltip.svg)

## I markering

`tooltip` er en egenskap ved hver widget, så det er én linje der widgeten enn er deklarert:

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

En cluster tar ett verktøytips per element (`tooltips`); et element uten viser clusterens eget `tooltip`. En widget
uten verktøytips viser det nærmeste forfaren som har et, sier.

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

Bildet er Shift+F11 trykket på den andre avmerkingsboksen: `app.show_focus_tooltip()` gjør det samme fra kode. En
widget som tegner flere ting, svarer etter sted ved å overstyre `tooltip_at(x, y)`, og sier hvor tastaturet er blant
dem med `tooltip_anchor()`:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Taster i et verktøytips

En vanlig streng vises som den er, tilder og alt, så en sti trenger aldri escaping. For å fremheve en tast i
verktøytipsets `key`-farge bygger du teksten med `with_keys`, som gjør den til `Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Egenskaper

| På enhver widget | Hva det er |
|---|---|
| `tooltip` | Det musen som hviler på den, viser; `""` for ingenting. |
| `tooltip_passes` | Om den, uten et eget, lar forfedrene svare. `False` på en listes rullefelt. |
| `tooltip_at(x, y)` | Verktøytipset i et punkt i dens egne koordinater: `tooltip`, med mindre den er overstyrt. |
| `tooltip_anchor()` | Hvor tastaturet er i den, for Shift+F11: skrivemerket (caret), ellers hjørnet. |

| På programmet | Hva det er |
|---|---|
| `tooltip_delay` | Millisekunder pekeren hviler før boksen vises. |
| `show_focus_tooltip()` | Viser tastaturets verktøytips nå; `False` der det ikke finnes noe. |

Selve `Tooltip`-widgeten har `text` (en linje per `\n`) og `anchor`, pekerens celle. Den plasserer seg én celle under
og til høyre for ankeret, eller til venstre for det eller over det der den ellers ville gå forbi kanten, og bryter
linjer som er bredere enn skjermen. `::key`-delen farger taster som er navngitt i `Markup`.

## Se også

- [`Tooltip` i bibliotekreferansen](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), en boks som forsvinner av seg selv
- [Widget](widget.md), der `tooltip` er deklarert
