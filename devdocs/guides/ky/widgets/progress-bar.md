<!-- source: 78e589ee2582 -->
# ProgressBar

Иш аткарылган сайын толгон тилке: `total`'дан `value`, DOS Navigator'дун индикатор символдору менен тартылат,
аткарылган бөлүгү `█` жана калганы `▒`. Анын узундугу аны жайгаштырган тарап айткандай; анын жанындагы пайызды же
санды өзүңүз жазасыз.

![Файлдарды көчүрүп жаткан диалог: тилкенин бештен экиси толгон, астында 40%](../../en/widgets/shots/progress-bar.svg)

## Белгилөөдө

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar

#: How far a copy has got.
CopyProgress(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Copying"
    buttons: "none"

    #: Bytes copied so far, and how many there are.
    property done: 0
    property size: 0

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        text: "readme.txt"

    ProgressBar:
        id: bar
        y: 4
        anchors:
            left: 2
            right: 2
        value: root.done
        total: root.size

    StaticText:
        y: 5
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "%d%%" % bar.percent
```

`value` менен `total`'ды ишти эсептеген нерсеге байланыштырыңыз; алардын бири өзгөргөн сайын тилке кайра тартылат.

## Python'до

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar


def example() -> Dialog:
    dialog = Dialog(title="Copying", buttons="none", modal_width=40, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=36, text="readme.txt")
    bar = ProgressBar(parent=dialog, x=2, y=4, width=36)
    bar.total = 2_000_000                     # its own values are assigned, not passed
    bar.value = 800_000                       # from the worker's progress, as it goes
    StaticText(parent=dialog, x=2, y=5, width=36, align="center", text=f"{bar.percent}%")
    return dialog
```

Агымда аткарылган иш жөнөкөй талааларга кабарлайт; аларды `value`'га цикл ичинде көчүрүңүз (таймер же жөнөтүлгөн
окуя менен), эч качан агымдын өзүнөн эмес.

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `value` | `0` | Иш канчалык алдыга жылды. |
| `total` | `0` | Иш канчага чейин барат. `0` же андан аз — ичинде эч нерсеси жок иш, аткарылган деп көрсөтүлөт. |
| `fraction` | эсептелет | Канчасы аткарылды, 0дөн 1ге чейин. |
| `percent` | эсептелет | Бүтүн пайыз, ылдый тегеректелген: бүткөндө гана 100. |

| Стиль касиети | Демейки | Эмне |
|---|---|---|
| `chars` | `dos` | Символдор: `dos` (`█▒`) же `ascii` (`#.`). |
| `::done` бөлүгү | виджеттин стили | Аткарылган бөлүк, стилдер таблицасы аны калганынан башкача боёшу үчүн. |

Анын бийиктиги демейки боюнча бир сап. Өзүнүн `tooltip`'и жок болсо, чычканды анын үстүнө токтотуу канчасы
аткарылганын, канчадан экенин жана канчасы калганын так көрсөтөт.

## Ошондой эле караңыз

- [`ProgressBar` китепкананын маалымдамасында](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- аягын билүүгө мүмкүн болбогон иш үчүн [Spinner](spinner.md)
- агымдан кабарлоо үчүн [Окуялар цикли](../02-event-loop.md)
