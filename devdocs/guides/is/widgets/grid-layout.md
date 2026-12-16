<!-- source: 579f523063ca -->
# GridLayout

Börn í jafnstórum reitum, ákveðinn fjöldi dálka á breidd, fyllt röð fyrir röð. Hún teiknar ekkert sjálf: hún
staðsetur aðeins börnin sín, svo hér er hún sýnd þar sem hún heldur á talnaborði úr hnöppum í svarglugga.

![Svargluggi með níu hnöppum í hnitaneti, þrír sinnum þrír](../../en/widgets/shots/grid-layout.svg)

## Í ívafi

Börnin fá hvorki `x`, `y` né stærð: uppröðunin gefur hverju þeirra reit. Uppröðunin sjálf er staðsett eins og hvert
annað barn svargluggans.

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

## Í Python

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

Barn sem bætt er við síðar (`keys.add(...)`) eða barn sem er falið (`button.visible = False`) raðar hinum upp á nýtt:
falið barn fær engan reit.

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `columns` | `1` | Hversu margir reitir eru í röð. Raðirnar eru eins margar og sýnilegu börnin þurfa. |
| `spacing` | `0` | Auðir reitir milli tveggja dálka, og milli tveggja raða. |

Hver dálkur er jafnbreiður hinum og hver röð jafnhá; reitirnir sem deilingin skilur eftir fara til síðustu dálkanna
og raðanna. Engar spannanir eru til og engar stærðir fyrir einstaka dálka, og vísbendingar barnanna `basis` og
`grow` eru hunsaðar.

## Sjá einnig

- [`GridLayout` í uppflettiriti forritasafns](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Svargluggar og stýringar](../09-dialogs-and-controls.md#uppraðanir)
