<!-- source: b17231b80132 -->
# Label

Yanındakı idarəetmə elementinə aid başlıq: Turbo Vision-un `TLabel`-ı. Onun işarələnmiş hərfi və ya ona klik klaviaturanı `link`-in adlandırdığı idarəetmə elementinə keçirir və o element klaviaturanı saxladıqca başlıq işıqlanır.

![Dialoqda iki daxiletmə sətrinin yanında iki nişan](../../en/widgets/shots/label.svg)

## Nişanlamada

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

`link` eyni sənəddən bir `id` alır. Başlıq və onun sətri yan-yana o qədər tez-tez olur ki, onların öz vidceti var: [Field](field.md).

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

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `text` | `""` | Başlıq; içindəki bir `~A~` hissəsi ona çatan hərfi göstərir. |
| `align` | `"left"` | `left`, `center` və ya `right`. |
| `link` | `None` | Bu başlığın aid olduğu idarəetmə elementi; nişanlamada eyni sənəddən bir `id`. |

## Düymələr

| Düymə | Nə edir |
|---|---|
| Alt+hərf | Klaviaturanı bağlı idarəetmə elementinə keçirir; hərf `~`-in işarələdiyidir |

Nişana klik də eyni şeyi edir. Nişanın özü heç vaxt klaviaturanı götürmür.

## Həmçinin baxın

- [`Label` kitabxana arayışında](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Dialoqlar və idarəetmə elementləri](../09-dialogs-and-controls.md)
