<!-- source: b17231b80132 -->
# Label

Popis, ktorý patrí k ovládaciemu prvku vedľa neho: `TLabel` z Turbo Vision. Jeho označené písmeno alebo kliknutie naň
presunie klávesnicu do ovládacieho prvku, ktorý menuje jeho `link`, a rozsvieti sa, kým má ten prvok klávesnicu.

![Dve menovky vedľa dvoch vstupných riadkov v dialógovom okne](../../en/widgets/shots/label.svg)

## V značkovaní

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

`link` berie `id` z toho istého dokumentu. Popis a jeho riadok vedľa seba sú dosť bežné na to, aby mali vlastný
widget: [Field](field.md).

## V Pythone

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

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `text` | `""` | Popis s jedným úsekom `~A~`, ktorý označuje písmeno, ktorým sa k nemu dostanete. |
| `align` | `"left"` | `left`, `center` alebo `right`. |
| `link` | `None` | Ovládací prvok, ku ktorému tento popis patrí; v značkovaní `id` z toho istého dokumentu. |

## Klávesy

| Kláves | Čo robí |
|---|---|
| Alt+písmeno | Presunie klávesnicu do prepojeného ovládacieho prvku; písmeno je to, ktoré označuje `~` |

Kliknutie na menovku urobí to isté. Samotná menovka nikdy neprevezme klávesnicu.

## Pozri tiež

- [`Label` v referenčnej príručke knižnice](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Dialógové okná a ovládacie prvky](../09-dialogs-and-controls.md)
