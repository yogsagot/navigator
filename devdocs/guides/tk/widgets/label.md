<!-- source: b17231b80132 -->
# Label

Ýanyndaky dolandyryş elementine degişli ýazgy: Turbo Vision-yň `TLabel`-i. Onuň bellenen harpy ýa-da oňa basmak
klawiaturany onuň `link`-iniň atlandyrýan dolandyryş elementine geçirýär, şol element klawiaturany saklaýan wagty
bolsa ol ýagtylýar.

![Dialog penjiresinde iki girizme setiriniň ýanynda iki ýazgy](../../en/widgets/shots/label.svg)

## Belgilemede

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

`link` şol resminamadaky `id`-ni alýar. Ýazgy we onuň setiri ýanaşyk gelmegi şeýle ýygy duşýar welin, onuň öz
widjeti bar: [Field](field.md).

## Python-da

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

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `text` | `""` | Ýazgy, oňa ýetýän harpy belleýän bir `~A~` bölegi bilen. |
| `align` | `"left"` | `left`, `center` ýa-da `right`. |
| `link` | `None` | Bu ýazgynyň degişli dolandyryş elementi; belgilemede şol resminamadaky `id`. |

## Düwmeler

| Düwme | Näme edýär |
|---|---|
| Alt+harp | Klawiaturany baglanan dolandyryş elementine geçirýär, harp `~` belleýän harpdyr |

Ýazga basmak hem şony edýär. Ýazgynyň özi hiç haçan klawiaturany almaýar.

## Şeýle hem serediň

- [`Label` kitaphana salgylanmasynda](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Dialog penjireleri we dolandyryş elementleri](../09-dialogs-and-controls.md)
