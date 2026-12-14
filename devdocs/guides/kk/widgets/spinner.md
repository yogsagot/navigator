<!-- source: b45439e2b546 -->
# Spinner

Жұмыс жүріп жатқанда айналатын бір ұяшық: соңын болжау мүмкін емес жұмысқа арналған, *Файл оқылуда* деп тұрған
терезе қатып қалған бағдарлама сияқты көрінбеуі үшін. Ол экранда тұрғанда әр `interval` миллисекунд сайын өздігінен
келесі кадрға өтеді.

![Файлды оқып жатқан терезе, хабарының жанында айналып тұрған спиннер](../../en/widgets/shots/spinner.svg)

## Белгілеуде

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

## Python-да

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

Ол орнатылғанда (mount) айнала бастайды, ал алынып тасталғанда тоқтайды: қолмен бастайтын немесе тоқтататын ештеңе
жоқ. Оны тоқтатып қою үшін `interval` мәнін `0` етіңіз немесе жұмыс біткенде оны жасырыңыз (`visible`).

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `interval` | `100` | Кадрлар арасындағы миллисекундтар; `0` немесе одан кем болса, ол тоқтап тұрады. |
| `frame` | `0` | Қай кадр көрсетіліп тұр; ол шексіз өсе береді, ұяшық оны жиынның ұзындығы бойынша модульмен көрсетеді. |

| Стиль қасиеті | Әдепкі | Бұл не |
|---|---|---|
| `frames` | `auto` | Ол айналатын таңбалар: `auto` және `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) немесе `ascii`. |

Оның өз мәндері кілттік аргумент ретінде берілмейді, құрылғаннан кейін меншіктеледі (`spinner.interval = 0`).

## Сондай-ақ қараңыз

- [`Spinner` кітапхана анықтамалығында](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- Ұзақтығы белгілі жұмыс үшін [ProgressBar](progress-bar.md)
- Сол сағатпен жұмыс істейтін [Timer](timer.md)
