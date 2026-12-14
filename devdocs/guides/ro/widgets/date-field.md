<!-- source: 9a294b3f4fbf -->
# DateField

Un titlu, o linie care conține o dată și butonul `▐↓▌`, care desfășoară un calendar din care se alege una: un
[Field](field.md) al cărui buton de istoric este un [DateButton](date-button.md). Linia este un
[MaskedLine](masked-line.md) cu cifre în locurile pe care i le dă `date_format`.

![Un câmp de dată care conține 15-03-2026 într-o casetă de dialog](../../en/widgets/shots/date-field.svg)

## În marcaj

```nml
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog

#: Ask when a task is due.
DueDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Due date"

    DateField:
        id: due
        x: 2
        y: 2
        width: 26
        height: 1
        label_text: "~D~ue on"
        label_width: 10
        date_format: "%d-%m-%Y"
```

Spre deosebire de un [Field](field.md), un `DateField` nu are o înălțime proprie: scrieți `height: 1`. `value` este
textul liniei, în forma dată de `date_format`. Dați-i o valoare inițială din Python (`dialog.due.value = "15-03-2026"`)
și citiți-o înapoi la fel; `datetime.datetime.strptime(value, format)` o transformă într-o dată.

## În Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Due date", modal_width=40, modal_height=8)
    due = DateField(parent=dialog, x=2, y=2, width=26, height=1, label_text="~D~ue on", label_width=10,
                    date_format="%d-%m-%Y")
    due.value = "15-03-2026"    # an alias of the line's value: set once the field is built
    return dialog
```

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `label_text` | `""` | Titlul, cu o singură secvență `~A~`. |
| `label_width` | `12` | Câte coloane ocupă titlul înainte de începutul liniei. |
| `date_format` | `"%d-%m-%Y"` | Cum scrie linia o dată, cu directivele lui `strftime`. |
| `value` | `""` | Textul din linie (un alias pentru `value` al lui `MaskedLine`). |

Copiii săi au id-uri: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) și `picker`
([DateButton](date-button.md)).

## Taste

| Tastă | Ce face |
|---|---|
| cifre | Se tastează peste locurile pe care li le dă formatul |
| Up, Down | Schimbă data cu poziția de sub cursorul de text: o zi sau zece, o lună sau zece, un an până la o mie |
| Alt+Down | Desfășoară calendarul |
| Alt+literă | Litera marcată a titlului mută focusul pe linie |

Pașii se reportează ca într-un calendar: `31-10-2026` plus o zi dă `01-11-2026`.

## Vedeți și

- [`DateField` în referința bibliotecii](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Casete de dialog și controale](../09-dialogs-and-controls.md)
