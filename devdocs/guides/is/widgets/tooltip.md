<!-- source: 9c2100ae9b4a -->
# Tooltip

Kassinn sem `tooltip` viðmótshluta er sýnd í: navkit setur einn upp við hlið músarbendilsins þegar músin hefur hvílt á
viðmótshluta sem hefur ábendingu, og tekur hann burt við næsta inntak. Shift+F11 sýnir ábendingu þess staðar þar sem
lyklaborðið er, fyrir skjáhermi sem tilkynnir ekki um kyrran músarbendil og fyrir þá sem grípa ekki til músarinnar.
Þú gefur textann; forritið býr til kassann.

![Svargluggi með fókus á seinni gátreitnum og ábendingu hans fyrir neðan hann](../../en/widgets/shots/tooltip.svg)

## Í ívafi

`tooltip` er eiginleiki allra viðmótshluta, svo að hann er ein lína hvar sem viðmótshlutanum er lýst:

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

Stýring af gerðinni `Cluster` tekur eina ábendingu fyrir hvert atriði (`tooltips`); atriði án hennar sýnir eigin
`tooltip` stýringarinnar. Viðmótshluti án ábendingar sýnir það sem næsti forfaðir sem hefur slíka segir.

## Í Python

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

Myndin sýnir Shift+F11 ýtt á seinni gátreitnum: `app.show_focus_tooltip()` gerir það sama úr kóða. Viðmótshluti sem
teiknar marga hluti svarar eftir staðsetningu með því að yfirskrifa `tooltip_at(x, y)` og segir hvar lyklaborðið er
meðal þeirra með `tooltip_anchor()`:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Lyklar í ábendingu

Venjulegur strengur er sýndur eins og hann er, tildur og allt, svo að slóð þarf aldrei lausnarstafi. Til að aðgreina
lykil í lit `key` ábendingarinnar skaltu búa textann til með `with_keys`, sem gerir hann að `Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Eiginleikar

| Á hvaða viðmótshluta sem er | Hvað það er |
|---|---|
| `tooltip` | Það sem músin sýnir þegar hún hvílir á honum; `""` fyrir ekkert. |
| `tooltip_passes` | Hvort hann, án eigin ábendingar, leyfir forfeðrum sínum að svara. `False` á skrunstiku lista. |
| `tooltip_at(x, y)` | Ábendingin á punkti í hans eigin hnitum: `tooltip`, nema yfirskrifað. |
| `tooltip_anchor()` | Hvar lyklaborðið er í honum, fyrir Shift+F11: innsetningarbendillinn, annars hornið. |

| Á forritinu | Hvað það er |
|---|---|
| `tooltip_delay` | Millisekúndur sem músarbendillinn hvílir áður en kassinn birtist. |
| `show_focus_tooltip()` | Sýnir ábendingu lyklaborðsins strax; `False` þar sem engin er. |

Viðmótshlutinn `Tooltip` sjálfur hefur `text` (lína fyrir hvert `\n`) og `anchor`, reit músarbendilsins. Hann
staðsetur sig einum reit fyrir neðan og hægra megin við akkerið, eða vinstra megin við það eða fyrir ofan það þar sem
hann færi annars út fyrir brúnina, og brýtur línur sem eru breiðari en skjárinn. Hlutinn `::key` litar lykla sem eru
nefndir í `Markup`.

## Sjá einnig

- [`Tooltip` í uppflettiriti forritasafns](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), kassi sem fer sjálfur
- [Widget](widget.md), þar sem `tooltip` er lýst
