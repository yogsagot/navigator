<!-- source: b17231b80132 -->
# Label

Podpis należący do kontrolki obok niego: `TLabel` z Turbo Vision. Jego oznaczona litera albo kliknięcie w niego
przenosi klawiaturę do kontrolki wskazanej przez `link`, a etykieta podświetla się, gdy ta kontrolka ma klawiaturę.

![Dwie etykiety obok dwóch wierszy wprowadzania w oknie dialogowym](../../en/widgets/shots/label.svg)

## W znacznikach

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

`link` przyjmuje `id` z tego samego dokumentu. Podpis i wiersz obok siebie są na tyle częste, że mają własny widżet:
[Field](field.md).

## W Pythonie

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

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `text` | `""` | Podpis z jednym fragmentem `~A~` oznaczającym literę, która do niego prowadzi. |
| `align` | `"left"` | `left`, `center` lub `right`. |
| `link` | `None` | Kontrolka, do której należy podpis; w znacznikach `id` z tego samego dokumentu. |

## Klawisze

| Klawisz | Co robi |
|---|---|
| Alt+litera | Przenosi klawiaturę do powiązanej kontrolki; litera to ta oznaczona przez `~` |

Kliknięcie etykiety robi to samo. Sama etykieta nigdy nie przejmuje klawiatury.

## Zobacz też

- [`Label` w dokumentacji biblioteki](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Okna dialogowe i kontrolki](../09-dialogs-and-controls.md)
