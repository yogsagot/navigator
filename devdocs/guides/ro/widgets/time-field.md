<!-- source: 2238d4e7a151 -->
# TimeField

Un titlu, o linie care conține o oră și butonul `▐↓▌` care desfășoară un cadran de ceas din care se alege una: un
[Field](field.md) al cărui buton de istoric este un [TimeButton](time-button.md). Linia este un
[MaskedLine](masked-line.md) cu cifre în pozițiile pe care i le dă `time_format`.

![Un câmp de oră care conține 09:30:00 într-o casetă de dialog](../../en/widgets/shots/time-field.svg)

## În marcaj

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField

#: Ask when the alarm rings.
AlarmDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Alarm"

    TimeField:
        id: rings
        x: 2
        y: 2
        width: 24
        height: 1
        label_text: "~R~ings at"
        label_width: 10
        time_format: "%H:%M:%S"
```

Ca și un [DateField](date-field.md), un `TimeField` nu are înălțime proprie: scrieți `height: 1`. `value` este textul
liniei în forma dată de `time_format`; setați-l după ce câmpul a fost construit.

Un format pe 12 ore (`%I:%M %p`) se citește și se scrie cu `am`/`pm`; un format fără `%S` lasă secundele și în afara
cadranului.

## În Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField


def example() -> Dialog:
    dialog = Dialog(title="Alarm", modal_width=40, modal_height=8)
    rings = TimeField(parent=dialog, x=2, y=2, width=24, height=1, label_text="~R~ings at", label_width=10,
                      time_format="%H:%M:%S")
    rings.value = "09:30:00"    # an alias of the line's value: set once the field is built
    return dialog
```

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `label_text` | `""` | Titlul, cu o secvență `~A~`. |
| `label_width` | `12` | Câte coloane ocupă titlul înainte să înceapă linia. |
| `time_format` | `"%H:%M:%S"` | Cum scrie linia o oră, în directivele lui `strftime`. |
| `value` | `""` | Textul din linie (un alias al `value` din `MaskedLine` al său). |

Copiii săi au id-uri: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) și `picker`
([TimeButton](time-button.md)).

## Taste

| Tastă | Ce face |
|---|---|
| cifre | Se tastează peste pozițiile pe care le dă formatul |
| Up, Down | Modifică ora cu un pas în poziția de sub cursorul de text (caret), reluând ciclul zilei |
| Alt+Down | Desfășoară cadranul de ceas |
| Alt+literă | Litera marcată a titlului dă focusul liniei |

Pașii se reportează ca la un ceas: `23:59:30` plus un minut înseamnă `00:00:30`.

## Vedeți și

- [`TimeField` în referința bibliotecii](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Casete de dialog și controale](../09-dialogs-and-controls.md)
