<!-- source: c5da391243bf -->
# InputLine

Testu editagarriko lerro bat, testu-kurtsore batekin: Turbo Vision-en `TInputLine`. Normalean elkarrizketa-koadro
batean dago, askotan [Field](field.md) baten barruan, zeinak etiketa bat eta historia-botoi bat gehitzen dituen.

![Sarrera-lerro bat elkarrizketa-koadro batean, «readme.txt» duela](../../en/widgets/shots/input-line.svg)

## Markaketan

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a new name.
RenameDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Rename"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~N~ew name"
        link: new_name

    InputLine:
        id: new_name
        x: 13
        y: 2
        anchors:
            right: 2
        max_length: 255
```

`value` propietateari hasierako balioa ematen zaio, inoiz ez da lotzen: widgetak tekla-sakatze bakoitzean esleitzen
du. Eman hasierako testua Pythonetik (`dialog.new_name.value = "readme.txt"`) edo eraikitzailearen gako-hitzezko
argumentu gisa.

## Pythonen

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Rename", modal_width=40, modal_height=8)
    name = InputLine(parent=dialog, x=13, y=2, width=25, value="readme.txt", max_length=255)
    Label(parent=dialog, x=2, y=2, width=10, text="~N~ew name", link=name)
    return dialog
```

Irakurri testua `accept()` metodotik edo elkarrizketa-koadroak erantzun ondoren: `name.value`.

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `value` | `""` | Testua. Hasierako balioa ematen zaio, inoiz ez da lotzen. |
| `max_length` | `0` | Onartzen duen testurik luzeena; `0` mugarik ez izateko. |
| `password` | `False` | Karaktere bakoitza `*` gisa erakusten du eta ez du ezer kopiatzen. |

## Teklak

| Tekla | Zer egiten duen |
|---|---|
| Left, Right, Home, End | Testu-kurtsorea mugitzen dute; Ctrl+Left/Right hitzez hitz; Shift-ekin, hautatu |
| Backspace, Delete | Karaktere bat ezabatzen dute, edo hautapena |
| Ctrl+Insert, Ctrl+C | Hautapena kopiatzen dute |
| Shift+Insert, Ctrl+V | Itsatsi |
| Down | Historia zabaltzen du, lerroak bat duenean |

Sakatze batek testu-kurtsorea sagu-erakuslearen azpian jartzen du, arrastatzeak hautatu egiten du eta klik bikoitz
batek hitz bat hautatzen du.

## Ikusi hauek ere

- [`InputLine` liburutegiaren erreferentzian](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Elkarrizketa-koadroak eta kontrolak](../09-dialogs-and-controls.md)
