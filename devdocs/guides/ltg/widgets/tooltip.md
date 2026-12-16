<!-- source: 9c2100ae9b4a -->
# Tooltip

Lūdzeņš, kurā ruoda lūgreika `tooltip`: navkit tū nūlik blokus pelis ruodeituojam, kod pele apsastuojuse iz lūgreika, kuram padūms ir, i nūjem pi nuokamuo īvoda. Shift+F11 paruoda padūmu tam, kur ir tastatura, terminalam, kurs naziņoj par apsastuojušu ruodeituoju, i tam, kurs piec pelis nasnīdz. Jius dūdit tekstu; lūdzeni taisa lītuotne.

![Dialogs ar fokusu iz ūtrū atzeimes lauku, zam tuo juo padūms](../../en/widgets/shots/tooltip.svg)

## Īzeimēšonā

`tooltip` ir kotra lūgreika eipašeiba, tuo ka tei ir vīna rinda tur, kur lūgreiks deklarāts:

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

`Cluster` pajem pa vīnam padūmam kotram elementam (`tooltips`); elements bez sova ruoda paša `Cluster` `tooltip`. Lūgreiks bez padūma ruoda tū, kū soka tyvuokais sencs, kuram padūms ir.

## Python kodā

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

Attālā ir Shift+F11, nūspīsts iz ūtrū atzeimes lauku: `app.show_focus_tooltip()` dora tū pošu nu koda. Lūgreiks, kurs zeimej vairuokys lītys, atbiļd piec vītys, puorrakstūt `tooltip_at(x, y)`, i ar `tooltip_anchor()` pasoka, kur storp tom ir tastatura:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Tausteni padūmā

Vīnkuoršs strings teik paruodeits taids, kaids ir, ar vysom tildem, tuo ka ceļu nikod navajag ekranēt. Kab izceltu tausteni padūma `key` kruosā, sastuodit tekstu ar `with_keys`, kas jū padora par `Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Eipašeibys

| Kotram lūgreikam | Kas tys ir |
|---|---|
| `tooltip` | Kū ruoda pele, apsastuojuse iz juo; `""` — nikuo. |
| `tooltip_passes` | Voi, ka jam nav sova padūma, jis ļaun atbiļdēt sencim. Ritjūslai sarokstā `False`. |
| `tooltip_at(x, y)` | Padūms punktā juo pošu koordinatuos: `tooltip`, ka nav puorraksteits. |
| `tooltip_anchor()` | Kur juos ir tastatura, Shift+F11 vajadzeibom: teksta kursors, cytaiž styurs. |

| Lītuotnei | Kas tys ir |
|---|---|
| `tooltip_delay` | Milisekundis, cik pelis ruodeituojs stuov, pyrma paruodās lūdzeņš. |
| `show_focus_tooltip()` | Paruoda tastaturys padūmu tagad; `False`, kur juo nav. |

Pošam `Tooltip` lūgreikam ir `text` (pa rindai iz `\n`) i `anchor`, ruodeituoja šyuna. Jis nūsastuoj vīnu šyunu zemuok i pa lobi nu `anchor`, voi pa kreisi voi viersā nu juo, kur cytaiž izīt par kraju, i puorlauž rindys, kuruos plotuokys par ekranu. Juo `::key` daļa nūkruosoj `Markup` nūsauktūs taustenus.

## Verīs ari

- [`Tooltip` bibliotekys rūkysgruomotā](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), lūdzeņš, kurs aizīt pats
- [Widget](widget.md), kur `tooltip` deklarāts
