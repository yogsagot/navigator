<!-- source: b45439e2b546 -->
# Spinner

İş gedərkən fırlanan bir xana: sonu bilinməyən iş üçün, ki *Fayl oxunur* deyən qutu donmuş proqram kimi görünməsin.
Ekranda olduğu müddətdə hər `interval` millisaniyədən bir özü irəliləyir.

![Fayl oxuyan qutu, mesajının yanında fırlanan spinner](../../en/widgets/shots/spinner.svg)

## Nişanlamada

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner

#: Work of unknown length.
ReadingBox(Dialog):
    modal_width: 34
    modal_height: 5
    title: ""
    buttons: "none"

    Spinner:
        id: spinner
        x: 9
        y: 2
        width: 1
        height: 1

    StaticText:
        x: 11
        y: 2
        width: 20
        text: "Reading file"
```

## Python-da

<!-- shot: 40x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner


def example() -> Dialog:
    dialog = Dialog(title="", buttons="none", modal_width=34, modal_height=5)
    Spinner(parent=dialog, x=9, y=2, width=1, height=1)
    StaticText(parent=dialog, x=11, y=2, width=20, text="Reading file")
    return dialog
```

Ağaca qoşulanda (mount) fırlanmağa başlayır, çıxarılanda dayanır: əl ilə başladıb-dayandırmaq lazım deyil. Onu
dayandırmaq üçün `interval`-ı `0` edin və ya iş bitəndə gizlədin (`visible`).

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `interval` | `100` | Kadrlar arasında millisaniyələr; `0` və ya daha az onu dayandırır. |
| `frame` | `0` | Hansı kadrın göstərildiyi; həmişəlik artır, xana onu dəstin uzunluğuna görə modulla göstərir. |

| Üslub xassəsi | Standart | Nədir |
|---|---|---|
| `frames` | `auto` | Fırlandığı simvollar: `auto` və `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) və ya `ascii`. |

Öz qiymətləri konstruktordan sonra mənimsədilir (`spinner.interval = 0`), açar sözlü arqument kimi verilmir.

## Həmçinin baxın

- [`Spinner` kitabxana arayışında](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- Uzunluğu bilinən iş üçün [ProgressBar](progress-bar.md)
- Eyni saatla işləyən [Timer](timer.md)
