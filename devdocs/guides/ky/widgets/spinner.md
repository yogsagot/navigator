<!-- source: b45439e2b546 -->
# Spinner

Иш жүрүп жатканда айланган бир уяча: аягын алдын ала айтуу мүмкүн болбогон иш үчүн, *Файл окулууда* деген кутуча
катып калган программадай көрүнбөшү үчүн. Ал экранда турганда ар бир `interval` миллисекунд сайын өзү алдыга жылат.

![Файлды окуп жаткан кутуча, билдирүүсүнүн жанында айлануучу индикатор](../../en/widgets/shots/spinner.svg)

## Белгилөөдө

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

## Python'до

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

Ал орнотулганда айлана баштайт жана алып салынганда токтойт: кол менен баштоонун же токтотуунун кереги жок. Аны
токтотуп коюу үчүн `interval` маанисин `0` кылыңыз, же иш бүткөндө аны жашырыңыз (`visible`).

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `interval` | `100` | Кадрлардын ортосундагы миллисекунддар; `0` же андан аз болсо, ал токтоп турат. |
| `frame` | `0` | Кайсы кадр көрсөтүлүүдө; ал токтобой өсө берет, уяча аны топтомдун узундугу боюнча модулу менен көрсөтөт. |

| Стиль касиети | Демейки | Эмне |
|---|---|---|
| `frames` | `auto` | Ал айланып өткөн символдор: `auto` жана `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) же `ascii`. |

Анын өз маанилери түзүлгөндөн кийин ыйгарылат (`spinner.interval = 0`), ачкыч сөз аргументтери катары берилбейт.

## Ошондой эле караңыз

- [`Spinner` китепкананын маалымдамасында](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md), узундугу белгилүү иш үчүн
- [Timer](timer.md), ошол эле саат менен иштейт
