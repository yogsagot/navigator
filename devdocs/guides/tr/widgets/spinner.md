<!-- source: b45439e2b546 -->
# Spinner

İş sürerken dönen tek bir hücre: sonu kestirilemeyen işler için; böylece *Reading file* diyen bir kutu donmuş bir
program gibi görünmez. Ekranda olduğu sürece her `interval` milisaniyede bir kendiliğinden ilerler.

![Bir dosyayı okuyan bir kutu; iletisinin yanında dönen bir döndürücü](../../en/widgets/shots/spinner.svg)

## İşaretleme dilinde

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

## Python'da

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

Ağaca takıldığında (mount) dönmeye başlar, kaldırıldığında durur: elle başlatılacak ya da durdurulacak bir şey
yoktur. Durdurmak için `interval`'ı `0` yapın ya da iş bitince onu gizleyin (`visible`).

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `interval` | `100` | Kareler arasındaki milisaniye; `0` ya da daha azı onu durdurur. |
| `frame` | `0` | Hangi karenin gösterildiği; sonsuza dek artar, hücre onu kümenin uzunluğuna göre modülüyle gösterir. |

| Stil özelliği | Varsayılan | Nedir |
|---|---|---|
| `frames` | `auto` | İçinden döndüğü karakterler: `auto` ve `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) ya da `ascii`. |

Kendi değerleri anahtar sözcük olarak verilmez, kurulumdan sonra atanır (`spinner.interval = 0`).

## Ayrıca bakınız

- [`Spinner`, kütüphane başvurusunda](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- Uzunluğu bilinen işler için [ProgressBar](progress-bar.md)
- Aynı saatle çalışan [Timer](timer.md)
