<!-- source: 9c2100ae9b4a -->
# Tooltip

Kutia në të cilën shfaqet `tooltip` i një widget-i: navkit e vendos pranë treguesit të miut kur miu ka qëndruar mbi
një widget që ka një të tillë, dhe e heq me hyrjen e radhës. Shift+F11 tregon këshillën (tooltip) e vendit ku është
tastiera, për një terminal që nuk raporton tregues të ndalur dhe për këdo që nuk e zgjat dorën te miu. Ju jepni
tekstin; kutinë e bën aplikacioni.

![Një kuti dialogu me kutinë e dytë të zgjedhjes në fokus, këshilla e saj e shfaqur poshtë saj](../../en/widgets/shots/tooltip.svg)

## Në shënjim

`tooltip` është veti e çdo widget-i, kështu që është një rresht kudo që deklarohet widget-i:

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

Një grup (cluster) merr një këshillë për çdo element (`tooltips`); një element pa këshillë tregon `tooltip` të vetë grupit. Një
widget pa këshillë tregon atë që thotë paraardhësi më i afërt që ka një të tillë.

## Në Python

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

Figura është Shift+F11 i shtypur mbi kutinë e dytë të zgjedhjes: `app.show_focus_tooltip()` bën të njëjtën gjë nga
kodi. Një widget që vizaton disa gjëra përgjigjet sipas vendit, duke mbishkruar `tooltip_at(x, y)`, dhe tregon se ku
ndodhet tastiera ndërmjet tyre me `tooltip_anchor()`:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Tastet në një këshillë

Një varg i thjeshtë tregohet ashtu siç është, me gjithë tildat, kështu që një shteg nuk ka kurrë nevojë për
shmangie. Për ta veçuar një tast me ngjyrën `key` të këshillës, ndërtojeni tekstin me `with_keys`, i cili e bën atë
`Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Vetitë

| Te çdo widget | Çfarë është |
|---|---|
| `tooltip` | Çfarë tregon miu kur qëndron mbi të; `""` për asgjë. |
| `tooltip_passes` | Nëse, pa një të vetën, u lë paraardhësve të përgjigjen. `False` te shiriti i lëvizjes së një liste. |
| `tooltip_at(x, y)` | Këshilla në një pikë në koordinatat e veta: `tooltip`, përveç nëse mbishkruhet. |
| `tooltip_anchor()` | Ku ndodhet tastiera në të, për Shift+F11: kursori i tekstit, përndryshe cepi. |

| Te aplikacioni | Çfarë është |
|---|---|
| `tooltip_delay` | Milisekondat që treguesi qëndron përpara se të shfaqet kutia. |
| `show_focus_tooltip()` | Tregon tani këshillën e tastierës; `False` kur nuk ka. |

Vetë widget-i `Tooltip` ka `text` (një rresht për çdo `\n`) dhe `anchor`, qelizën e treguesit. Ai vendoset një qelizë
poshtë dhe djathtas ankorës, ose majtas apo sipër saj kur do të kalonte skajin, dhe i mbështjell rreshtat më të gjerë
se ekrani. Pjesa e tij `::key` ngjyros tastet e emërtuara në `Markup`.

## Shihni edhe

- [`Tooltip` në referencën e bibliotekës](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), një kuti që ikën vetë
- [Widget](widget.md), ku deklarohet `tooltip`
