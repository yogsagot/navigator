<!-- source: ab11515117ab -->
# CheckBoxes

Veerg teineteisest sõltumatuid sisse/välja-ruute: Turbo Visioni `TCheckBoxes`. Selle `value` on üks arv, iga elemendi
kohta üks bitt, nii et kolm ruutu, millest esimene ja viimane on märgitud, annavad `0b101`. See on
[Cluster](cluster.md), nagu ka [RadioButtons](radio-buttons.md).

![Kolm märkeruutu dialoogiaknas, esimene ja viimane märgitud, keskmine segaolekus](../../en/widgets/shots/check-boxes.svg)

## Märgistuses

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

Algsed märked andke Pythonist arvuna: `dialog.options.value = 0b101`.

## Pythonis

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

Lugege tulemus tagasi biti või pealdise järgi:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` näitab ruutu kujul `[?]`, ei sees ega väljas: üks dialoogiaken mitme asja kohta, mis omavahel ei ühti. Selline
bitt on `value`-s väljas. Vajutus viib selle sisse; `tristate`-is olev bitt võib uuesti `[?]` juurde tagasi tulla.

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `items` | `[]` | Pealdised, igaühel valikuline `~A~`-täht. |
| `value` | `0` | Märgitud ruudud, bitt *i* elemendi *i* kohta. |
| `mixed` | `0` | Ruudud, mida näidatakse kujul `[?]`. |
| `tristate` | `0` | Ruudud, mille vajutus võib tagasi `[?]` juurde viia. |
| `sel` | `0` | Element, millel on klaviatuur; selle liigutamine ei märgi midagi. |
| `enable_mask` | `-1` | Elemendid, mida saab muuta, igaühe kohta bitt; nullitud bitt muudab elemendi halliks. |
| `tooltips` | `[]` | Iga elemendi vihje (tooltip), `items`-iga samas järjekorras. |
| `checked` | | Märgitud pealdised ilma `~`-märkideta (ainult lugemiseks). |

Read, mis `height` sisse ei mahu, jätkuvad järgmises veerus. Märgid järgivad rakenduse valikut `--marks` (`[X]`,
`[■]`...) või stiiliomadust `look`.

## Klahvid

| Klahv | Mida see teeb |
|---|---|
| Up, Down, Home, End | Liigub elementide vahel |
| Left, Right | Järgmine veerg, kui neid on mitu |
| Space | Märgib elemendi või eemaldab märke |
| Alt+täht, täht | Märgib elemendi, mille pealdis selle tähe esile tõstab, või eemaldab märke |

Klõps märgib elemendi, mille kohal on hiirekursor.

## Vaata ka

- [`CheckBoxes` teegi teatmikus](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Dialoogiaknad ja juhtelemendid](../09-dialogs-and-controls.md)
