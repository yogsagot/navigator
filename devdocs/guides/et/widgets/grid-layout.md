<!-- source: 579f523063ca -->
# GridLayout

Lapsed võrdsetes lahtrites, kindla arvu veergude laiuselt, täidetuna rida rea haaval. See ei joonista ise midagi,
vaid ainult paigutab oma lapsi, seepärast on see siin näidatud dialoogiaknas nuppudest klahvistikku hoidmas.

![Dialoogiaken üheksa nupuga kolm korda kolm võrgustikus](../../en/widgets/shots/grid-layout.svg)

## Märgistuses

Lapsed ei võta `x`, `y` ega suurust: paigutus annab igaühele lahtri. Paigutus ise paigutatakse nagu iga teine
dialoogi laps.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout

#: A keypad.
KeypadDialog(Dialog):
    modal_width: 34
    modal_height: 14
    title: "Keypad"
    buttons: "ok"

    GridLayout:
        id: keys
        x: 2
        y: 2
        width: 30
        height: 8
        columns: 3
        spacing: 1

        Button:
            text: "~7~"
        Button:
            text: "~8~"
        Button:
            text: "~9~"
        Button:
            text: "~4~"
        Button:
            text: "~5~"
        Button:
            text: "~6~"
        Button:
            text: "~1~"
        Button:
            text: "~2~"
        Button:
            text: "~3~"
```

## Pythonis

<!-- shot: 40x16 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout


def example() -> Dialog:
    dialog = Dialog(title="Keypad", buttons="ok", modal_width=34, modal_height=14)
    keys = GridLayout(parent=dialog, x=2, y=2, width=30, height=8, columns=3, spacing=1)
    for digit in "789456123":
        Button(f"~{digit}~", parent=keys)
    return dialog
```

Hiljem lisatud laps (`keys.add(...)`) või peidetud laps (`button.visible = False`) paigutab ülejäänud ümber: peidetud
laps lahtrit ei saa.

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `columns` | `1` | Mitu lahtrit on reas. Ridu on nii palju, kui nähtavad lapsed vajavad. |
| `spacing` | `0` | Tühjad lahtrid kahe veeru vahel ja kahe rea vahel. |

Iga veerg on sama lai kui iga teine ja iga rida sama kõrge; jagamisest üle jäävad lahtrid lähevad viimastele
veergudele ja ridadele. Ühendatud lahtreid ega veerupõhiseid suurusi pole ning laste vihjeid `basis` ja `grow`
eiratakse.

## Vaata ka

- [`GridLayout` teegi teatmikus](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Dialoogiaknad ja juhtelemendid](../09-dialogs-and-controls.md#paigutused)
