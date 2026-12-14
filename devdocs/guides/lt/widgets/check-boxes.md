<!-- source: ab11515117ab -->
# CheckBoxes

Nepriklausomų įjungimo ir išjungimo langelių stulpelis: Turbo Vision `TCheckBoxes`. Jo `value` yra vienas skaičius,
po bitą kiekvienam elementui, todėl trys langeliai, kurių pažymėti pirmas ir paskutinis, skaitomi kaip `0b101`. Tai
[Cluster](cluster.md), kaip ir [RadioButtons](radio-buttons.md).

![Trys žymimieji langeliai dialogo lange: pirmas ir paskutinis pažymėti, vidurinis – mišrus](../../en/widgets/shots/check-boxes.svg)

## Žymėjime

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

Pažymėjimus iš Python nustatykite skaičiumi: `dialog.options.value = 0b101`.

## Python kalba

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

Perskaitykite juos pagal bitą arba pagal antraštę:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` rodo langelį kaip `[?]`, nei įjungtą, nei išjungtą: vienas dialogo langas keliems dalykams, kurie nesutaria.
Toks bitas `value` reikšmėje išjungtas. Paspaudus jis tampa įjungtas; `tristate` bitas gali vėl grįžti į `[?]`.

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `items` | `[]` | Antraštės, kiekviena su nebūtina `~A~` raide. |
| `value` | `0` | Pažymėti langeliai, bitas *i* elementui *i*. |
| `mixed` | `0` | Langeliai, rodomi kaip `[?]`. |
| `tristate` | `0` | Langeliai, kuriuos paspaudimas gali grąžinti į `[?]`. |
| `sel` | `0` | Elementas, ties kuriuo yra klaviatūra; jį perkėlus niekas nepažymima. |
| `enable_mask` | `-1` | Elementai, kuriuos galima keisti, po bitą kiekvienam; išvalytas bitas elementą papilkina. |
| `tooltips` | `[]` | Kiekvieno elemento patarimas, atitinkantis `items`. |
| `checked` | | Pažymėtų elementų antraštės be `~` žymių (tik skaitoma). |

Eilutės, netilpusios į `height`, tęsiasi kitame stulpelyje. Žymės atitinka programos `--marks` (`[X]`,
`[■]`...) arba stiliaus savybę `look`.

## Klavišai

| Klavišas | Ką jis daro |
|---|---|
| Up, Down, Home, End | Pereina tarp elementų |
| Left, Right | Kitas stulpelis, kai jų yra keli |
| Space | Pažymi elementą arba panaikina jo žymę |
| Alt+raidė, raidė | Pažymi elementą, kurio antraštėje ta raidė pažymėta, arba panaikina jo žymę |

Spustelėjimas pažymi elementą po pelės žymekliu.

## Taip pat žr.

- [`CheckBoxes` bibliotekos žinyne](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Dialogo langai ir valdymo elementai](../09-dialogs-and-controls.md)
