<!-- source: b17231b80132 -->
# Label

A mellette álló vezérlőelemhez tartozó felirat: a Turbo Vision `TLabel`-je. A megjelölt betűje, vagy egy rá való
kattintás, abba a vezérlőelembe viszi a billentyűzetet, amelyet a `link`-je megnevez, és kivilágosodik, amíg annál a
vezérlőelemnél van a billentyűzet.

![Két címke két beviteli sor mellett egy párbeszédablakban](../../en/widgets/shots/label.svg)

## A jelölőnyelvben

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a user and a host.
LoginDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Log in"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~U~ser"
        link: user

    InputLine:
        id: user
        x: 11
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 8
        text: "~H~ost"
        link: host

    InputLine:
        id: host
        x: 11
        y: 4
        anchors:
            right: 2
```

A `link` egy `id`-t vesz át ugyanabból a dokumentumból. Egy felirat és a sora egymás mellett elég gyakori ahhoz, hogy
saját widgete legyen: a [Field](field.md).

## Pythonban

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Log in", modal_width=40, modal_height=10)
    user = InputLine(parent=dialog, x=11, y=2, width=27, value="juris")
    host = InputLine(parent=dialog, x=11, y=4, width=27)
    Label(parent=dialog, x=2, y=2, width=8, text="~U~ser", link=user)
    Label(parent=dialog, x=2, y=4, width=8, text="~H~ost", link=host)
    return dialog
```

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `text` | `""` | A felirat, egyetlen `~A~` szakasszal, amely az odavivő betűt jelöli. |
| `align` | `"left"` | `left`, `center` vagy `right`. |
| `link` | `None` | A vezérlőelem, amelyhez ez a felirat tartozik; jelölésben egy `id` ugyanabból a dokumentumból. |

## Billentyűk

| Billentyű | Mit csinál |
|---|---|
| Alt+betű | A hozzákapcsolt vezérlőelembe viszi a billentyűzetet; a betű az, amelyet a `~` jelöl |

A címkére való kattintás ugyanezt teszi. Maga a címke soha nem kapja meg a billentyűzetet.

## Lásd még

- [`Label` a könyvtári referenciában](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Párbeszédablakok és vezérlőelemek](../09-dialogs-and-controls.md)
