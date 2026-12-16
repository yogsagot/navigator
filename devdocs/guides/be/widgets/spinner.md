<!-- source: b45439e2b546 -->
# Spinner

Адна ячэйка, што круціцца, пакуль ідзе праца: для працы, канец якой нельга прадказаць, каб скрынка з надпісам *Чытанне файла* не выглядала як завіслая праграма. Яна сама рухаецца далей кожныя `interval` мілісекунд, пакуль знаходзіцца на экране.

![Скрынка, якая чытае файл, побач з паведамленнем круціцца індыкатар](../../en/widgets/shots/spinner.svg)

## У разметцы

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

## У Python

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

Ён пачынае круціцца, калі яго мантуюць, і спыняецца, калі яго выдаляюць: уручную нічога запускаць або спыняць не трэба. Задайце `interval` роўным `0`, каб ён застыў, або схавайце яго (`visible`), калі праца скончаная.

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `interval` | `100` | Мілісекунды паміж кадрамі; `0` або менш спыняе яго. |
| `frame` | `0` | Які кадр паказваецца; лічыльнік расце бясконца, ячэйка паказвае яго па модулі даўжыні набору. |

| Уласцівасць стылю | Па змаўчанні | Што гэта |
|---|---|---|
| `frames` | `auto` | Сімвалы, праз якія ён круціцца: `auto` і `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) або `ascii`. |

Яго ўласныя значэнні прысвойваюцца пасля стварэння (`spinner.interval = 0`), а не перадаюцца як ключавыя аргументы.

## Глядзіце таксама

- [`Spinner` у даведніку па бібліятэцы](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) — для працы, даўжыня якой вядомая
- [Timer](timer.md), які працуе на тым жа гадзінніку
