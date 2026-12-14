<!-- source: 9c2100ae9b4a -->
# Tooltip

Okienko, v ktorom sa zobrazuje `tooltip` widgetu: navkit ho zobrazí vedľa ukazovateľa, keď myš zostane stáť nad
widgetom, ktorý ho má, a pri ďalšom vstupe ho odoberie. Shift+F11 zobrazí bublinovú nápovedu miesta, kde je
klávesnica, pre terminál, ktorý nehlási stojaci ukazovateľ, a pre každého, kto nesiaha po myši. Vy dodáte text;
okienko vytvorí aplikácia.

![Dialógové okno s fokusom na druhom začiarkavacom políčku a jeho bublinovou nápovedou pod ním](../../en/widgets/shots/tooltip.svg)

## V značkovaní

`tooltip` je vlastnosť každého widgetu, takže je to jeden riadok všade, kde sa widget deklaruje:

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

Skupina (cluster) prijíma jednu bublinovú nápovedu na položku (`tooltips`); položka bez nej zobrazí vlastnú
`tooltip` skupiny. Widget bez bublinovej nápovedy zobrazí to, čo hovorí najbližší predok, ktorý ju má.

## V Pythone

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

Obrázok zachytáva Shift+F11 stlačené na druhom začiarkavacom políčku: `app.show_focus_tooltip()` urobí to isté z
kódu. Widget, ktorý vykresľuje viacero vecí, odpovedá podľa miesta prepísaním `tooltip_at(x, y)` a pomocou
`tooltip_anchor()` hovorí, kde medzi nimi je klávesnica:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Klávesy v bublinovej nápovede

Obyčajný reťazec sa zobrazí tak, ako je, aj s vlnovkami, takže cestu nikdy netreba escapovať. Ak chcete kláves
odlíšiť farbou `key` bublinovej nápovedy, zostavte text pomocou `with_keys`, ktorá z neho urobí `Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Vlastnosti

| Na každom widgete | Čo to je |
|---|---|
| `tooltip` | Čo zobrazí myš, ktorá nad ním zostane stáť; `""` pre nič. |
| `tooltip_passes` | Či, ak nemá vlastnú, nechá odpovedať svojich predkov. `False` na posuvníku zoznamu. |
| `tooltip_at(x, y)` | Bublinová nápoveda v bode jeho vlastných súradníc: `tooltip`, ak nie je prepísaná. |
| `tooltip_anchor()` | Kde v ňom je klávesnica, pre Shift+F11: textový kurzor, inak roh. |

| Na aplikácii | Čo to je |
|---|---|
| `tooltip_delay` | Milisekundy, počas ktorých ukazovateľ stojí, kým sa okienko zobrazí. |
| `show_focus_tooltip()` | Hneď zobrazí bublinovú nápovedu klávesnice; `False` tam, kde žiadna nie je. |

Samotný widget `Tooltip` má `text` (riadok na každé `\n`) a `anchor`, bunku ukazovateľa. Umiestni sa o bunku pod a
vpravo od kotvy, alebo vľavo či nad ňou tam, kde by presiahol okraj, a zalamuje riadky širšie ako obrazovka. Jeho
časť `::key` farbí klávesy pomenované v `Markup`.

## Pozri tiež

- [`Tooltip` v referenčnej príručke knižnice](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), okienko, ktoré samo zmizne
- [Widget](widget.md), kde je `tooltip` deklarovaná
