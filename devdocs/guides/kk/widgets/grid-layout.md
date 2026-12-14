<!-- source: 579f523063ca -->
# GridLayout

Тұрақты бағандар санындағы бірдей ұяшықтарға жол-жолымен толтырылатын еншілес виджеттер. Ол өзі ештеңе
сызбайды: тек еншілес виджеттерін орналастырады, сондықтан мұнда диалог терезесіндегі батырмалар пернетақтасын
ұстап тұрған күйде көрсетілген.

![Үшке үш тормен орналасқан тоғыз батырмасы бар диалог терезесі](../../en/widgets/shots/grid-layout.svg)

## Белгілеуде

Еншілес виджеттер `x`, `y` немесе өлшем алмайды: орналасу әрқайсысына ұяшық береді. Орналасудың өзі диалог
терезесінің кез келген басқа еншілес виджеті сияқты орналастырылады.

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

## Python-да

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

Кейін қосылған еншілес виджет (`keys.add(...)`) немесе жасырылған виджет (`button.visible = False`) қалғандарын
қайта орналастырады: жасырын еншілес виджетке ұяшық берілмейді.

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `columns` | `1` | Бір жолдағы ұяшықтар саны. Жолдар көрінетін еншілес виджеттерге қанша керек болса, сонша. |
| `spacing` | `0` | Екі бағанның арасындағы және екі жолдың арасындағы бос ұяшықтар. |

Әр баған басқаларымен бірдей енде, әр жол бірдей биіктікте; бөлуден артылған ұяшықтар соңғы бағандар мен жолдарға
беріледі. Біріктірілген ұяшықтар мен бағанға бөлек өлшемдер жоқ, ал еншілес виджеттердің `basis` және `grow`
нұсқаулары еленбейді.

## Сондай-ақ қараңыз

- [`GridLayout` кітапхана анықтамалығында](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Диалог терезелері және басқару элементтері](../09-dialogs-and-controls.md#орналасулар)
