<!-- source: 9c2100ae9b4a -->
# Tooltip

Lodziņš, kurā tiek rādīts logrīka `tooltip`: navkit to parāda blakus peles rādītājam, kad pele ir pakavējusies virs logrīka, kam tāds ir, un noņem pie nākamās ievades. Shift+F11 parāda tās vietas rīka padomu, kur atrodas tastatūra, terminālim, kas neziņo par nekustīgu rādītāju, un tiem, kas pēc peles nesniedzas. Jūs dodat tekstu; lodziņu izveido lietotne.

![Dialogs ar fokusu uz otro izvēles rūtiņu un tās rīka padomu zem tās](../../en/widgets/shots/tooltip.svg)

## Iezīmēšanā

`tooltip` ir katra logrīka īpašība, tāpēc tā ir viena rinda tur, kur logrīks tiek deklarēts:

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

Klasteris pieņem vienu rīka padomu katram vienumam (`tooltips`); vienums bez sava padoma rāda paša klastera `tooltip`. Logrīks bez rīka padoma rāda to, ko saka tuvākais sencis, kam tāds ir.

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

Attēlā ir Shift+F11, nospiests uz otrās izvēles rūtiņas: `app.show_focus_tooltip()` dara to pašu no koda. Logrīks, kas zīmē vairākas lietas, atbild pēc vietas, pārdefinējot `tooltip_at(x, y)`, un ar `tooltip_anchor()` pasaka, kur starp tām atrodas tastatūra:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Taustiņi rīka padomā

Vienkārša virkne tiek rādīta tāda, kāda tā ir, ar visām tildēm, tāpēc ceļš nekad nav jāaizsargā. Lai izceltu taustiņu rīka padoma krāsā `key`, veidojiet tekstu ar `with_keys`, kas to padara par `Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Īpašības

| Jebkuram logrīkam | Kas tā ir |
|---|---|
| `tooltip` | Ko rāda pele, kas pakavējas virs tā; `""` – nekā. |
| `tooltip_passes` | Vai tas, ja tam nav sava padoma, ļauj atbildēt saviem senčiem. Saraksta ritjoslai `False`. |
| `tooltip_at(x, y)` | Rīka padoms punktā tā paša koordinātās: `tooltip`, ja nav pārdefinēts. |
| `tooltip_anchor()` | Kur tajā atrodas tastatūra, priekš Shift+F11: teksta kursors, citādi stūris. |

| Lietotnei | Kas tā ir |
|---|---|
| `tooltip_delay` | Milisekundes, cik ilgi rādītājam jāpakavējas, pirms parādās lodziņš. |
| `show_focus_tooltip()` | Tūlīt parāda tastatūras vietas rīka padomu; `False`, ja tāda nav. |

Pašam logrīkam `Tooltip` ir `text` (rinda katram `\n`) un `anchor`, rādītāja šūna. Tas novietojas vienu šūnu zem enkura un pa labi no tā, vai pa kreisi vai virs tā, ja citādi pārsniegtu malu, un pārnes rindas, kas platākas par ekrānu. Tā daļa `::key` iekrāso taustiņus, kas nosaukti `Markup`.

## Skatīt arī

- [`Tooltip` bibliotēkas rokasgrāmatā](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), lodziņš, kas pazūd pats
- [Widget](widget.md), kur `tooltip` ir deklarēts
