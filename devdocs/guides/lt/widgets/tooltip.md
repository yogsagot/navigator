<!-- source: 9c2100ae9b4a -->
# Tooltip

Langelis, kuriame rodomas valdiklio `tooltip`: navkit jį parodo šalia pelės žymeklio, kai pelė pastovi ant valdiklio,
turinčio patarimą, ir paslepia gavęs kitą įvestį. Shift+F11 parodo ten, kur yra klaviatūra, esančio elemento patarimą:
terminalui, kuris nepraneša apie stovintį žymeklį, ir tam, kas nesiekia pelės. Jūs pateikiate tekstą, o langelį
sukuria programa.

![Dialogo langas, kurio antrasis žymimasis langelis turi fokusą, o po juo rodomas jo patarimas](../../en/widgets/shots/tooltip.svg)

## Žymėjime

`tooltip` yra kiekvieno valdiklio savybė, todėl tai viena eilutė ten, kur valdiklis aprašomas:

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

Grupė priima po vieną patarimą kiekvienam elementui (`tooltips`); elementas, kuris jo neturi, rodo pačios grupės
`tooltip`. Valdiklis be patarimo rodo artimiausio jį turinčio protėvio patarimą.

## Python kalba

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

Paveikslėlyje – Shift+F11, paspaustas ant antrojo žymimojo langelio: `app.show_focus_tooltip()` iš kodo daro tą patį.
Valdiklis, kuris piešia kelis dalykus, atsako pagal vietą, perrašydamas `tooltip_at(x, y)`, o kur tarp jų yra
klaviatūra, nurodo su `tooltip_anchor()`:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Klavišai patarime

Paprasta eilutė rodoma tokia, kokia yra, su visais tildės ženklais, todėl kelio niekada nereikia ekranuoti. Kad
klavišas patarime išsiskirtų `key` spalva, sukurkite tekstą su `with_keys`, kuris paverčia jį `Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Savybės

| Bet kuriame valdiklyje | Kas tai yra |
|---|---|
| `tooltip` | Ką rodo ant jo pastovinti pelė; `""` – nieko. |
| `tooltip_passes` | Ar, neturėdamas savo patarimo, jis leidžia atsakyti protėviams. Sąrašo slinkties juostoje `False`. |
| `tooltip_at(x, y)` | Patarimas taške, nurodytame jo paties koordinatėmis: `tooltip`, nebent perrašyta. |
| `tooltip_anchor()` | Kur jame yra klaviatūra, Shift+F11 klavišui: teksto žymeklis, kitaip kampas. |

| Programoje | Kas tai yra |
|---|---|
| `tooltip_delay` | Kiek milisekundžių žymeklis turi pastovėti, kol parodomas langelis. |
| `show_focus_tooltip()` | Iš karto parodo klaviatūros vietos patarimą; `False`, kur jo nėra. |

Pats valdiklis `Tooltip` turi `text` (eilutė už kiekvieną `\n`) ir `anchor`, žymeklio langelį. Jis atsiduria vienu
langeliu žemiau ir dešiniau inkaro, o ten, kur išeitų už krašto, – kairiau arba aukščiau jo, ir laužo už ekraną
platesnes eilutes. Jo dalis `::key` nuspalvina `Markup` nurodytus klavišus.

## Taip pat žr.

- [`Tooltip` bibliotekos žinyne](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), langelis, kuris išnyksta pats
- [Widget](widget.md), kur aprašyta `tooltip`
