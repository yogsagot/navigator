<!-- source: b17231b80132 -->
# Label

Popisek, který patří k ovládacímu prvku vedle sebe: `TLabel` z Turbo Vision. Jeho označené písmeno nebo kliknutí na
něj přenese klávesnici do ovládacího prvku, který jmenuje jeho `link`, a rozsvítí se, dokud ten prvek klávesnici má.

![Dva popisky vedle dvou vstupních řádků v dialogovém okně](../../en/widgets/shots/label.svg)

## Ve značkování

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

`link` bere `id` ze stejného dokumentu. Popisek a jeho řádek vedle sebe jsou tak běžné, že mají vlastní widget:
[Field](field.md).

## V Pythonu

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

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `text` | `""` | Popisek s jedním úsekem `~A~`, který označuje písmeno, jímž se k němu dostanete. |
| `align` | `"left"` | `left`, `center` nebo `right`. |
| `link` | `None` | Ovládací prvek, k němuž popisek patří; ve značkování `id` ze stejného dokumentu. |

## Klávesy

| Klávesa | Co dělá |
|---|---|
| Alt+písmeno | Přenese klávesnici do propojeného ovládacího prvku; písmeno je to, které označuje `~` |

Kliknutí na popisek udělá totéž. Popisek sám klávesnici nikdy nepřevezme.

## Viz také

- [`Label` v referenční příručce knihovny](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Dialogová okna a ovládací prvky](../09-dialogs-and-controls.md)
