<!-- source: 9c2100ae9b4a -->
# Tooltip

Polje, v katerem se prikaže `tooltip` gradnika: navkit ga postavi ob kazalec miške, ko miška počiva na gradniku, ki ga
ima, in ga odstrani ob naslednjem vnosu. Shift+F11 pokaže namig (tooltip) mesta, kjer je tipkovnica, za terminal, ki
ne sporoča mirujočega kazalca miške, in za vse, ki ne sežejo po miški. Vi podate besedilo; polje naredi aplikacija.

![Pogovorno okno s fokusom na drugem potrditvenem polju in njegovim namigom pod njim](../../en/widgets/shots/tooltip.svg)

## V oznakah

`tooltip` je lastnost vsakega gradnika, zato je ena vrstica, kjer koli je gradnik deklariran:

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

Skupina sprejme po en namig za vsak element (`tooltips`); element brez njega pokaže lastni `tooltip` skupine.
Gradnik brez namiga pokaže tisto, kar pove najbližji prednik, ki ga ima.

## V Pythonu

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

Slika je Shift+F11, pritisnjena na drugem potrditvenem polju: `app.show_focus_tooltip()` naredi isto iz kode.
Gradnik, ki izriše več stvari, odgovarja glede na mesto, tako da prepiše `tooltip_at(x, y)`, in s
`tooltip_anchor()` pove, kje med njimi je tipkovnica:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Tipke v namigu

Navaden niz se prikaže takšen, kot je, s tildami vred, zato pot nikoli ne potrebuje ubežnih znakov. Da tipko ločite v
barvi namiga `key`, sestavite besedilo z `with_keys`, ki naredi iz njega `Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Lastnosti

| Na vsakem gradniku | Kaj je |
|---|---|
| `tooltip` | Kar pokaže miška, ki počiva na njem; `""` za nič. |
| `tooltip_passes` | Ali, kadar nima lastnega, pusti odgovoriti prednikom. `False` na drsnem traku seznama. |
| `tooltip_at(x, y)` | Namig v točki v njegovih lastnih koordinatah: `tooltip`, razen če je prepisan. |
| `tooltip_anchor()` | Kje je v njem tipkovnica, za Shift+F11: kazalec besedila, sicer kot. |

| Na aplikaciji | Kaj je |
|---|---|
| `tooltip_delay` | Milisekunde, ki jih kazalec miške počiva, preden se polje prikaže. |
| `show_focus_tooltip()` | Takoj pokaže namig tipkovnice; `False`, kjer ga ni. |

Sam gradnik `Tooltip` ima `text` (vrstica za vsak `\n`) in `anchor`, celico kazalca miške. Postavi se celico pod
sidro in desno od njega ali levo od njega oziroma nad njim, kjer bi prešel rob, in prelomi vrstice, širše od zaslona.
Njegov del `::key` pobarva tipke, imenovane v `Markup`.

## Glejte tudi

- [`Tooltip` v referenčnem priročniku knjižnice](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), polje, ki izgine samo
- [Widget](widget.md), kjer je `tooltip` deklariran
