<!-- source: 78e589ee2582 -->
# ProgressBar

Ish bajarilgan sari toʻladigan chiziq: `total` dan `value`, DOS Navigator ning oʻlchagich belgilari bilan chiziladi,
bajarilgan qism uchun `█`, qolgani uchun `▒`. Uning uzunligi uni joylashtirgan vidjet aytganicha; yonidagi foiz yoki
sonni siz yozasiz.

![Fayllarni nusxalayotgan muloqot oynasi, chizigʻi beshdan ikki qismi toʻlgan va ostida 40%](../../en/widgets/shots/progress-bar.svg)

## Belgilashda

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

`value` va `total` ni ishni sanaydigan narsaga bogʻlang; ulardan biri oʻzgarganda chiziq qayta chiziladi.

## Python da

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

Oqimda bajariladigan ish oddiy maydonlarga hisobot beradi; ularni `value` ga hodisalar siklida (taymer yoki
yuborilgan hodisa orqali) koʻchiring, hech qachon oqimning oʻzidan emas.

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `value` | `0` | Ish qanchalik oldinga siljigani. |
| `total` | `0` | Ish qayergacha boradi. `0` yoki undan kami ichida hech narsa yoʻq ish, bajarilgan deb koʻrsatiladi. |
| `fraction` | hisoblanadigan | Qancha bajarilgani, 0 dan 1 gacha. |
| `percent` | hisoblanadigan | Butun foiz, pastga yaxlitlangan: 100 faqat tugaganda. |

| Uslub xususiyati | Standart | Nima u |
|---|---|---|
| `chars` | `dos` | Belgilar: `dos` (`█▒`) yoki `ascii` (`#.`). |
| `::done` qismi | vidjetning uslubi | Bajarilgan qism, uslublar jadvali uni qolganidan alohida ranglashi uchun. |

Uning balandligi standart boʻyicha bir qator. Oʻzining `tooltip` i boʻlmasa, sichqonchani uning ustida ushlab turish
qancha bajarilganini, qanchadan va qancha qolganini aniq koʻrsatadi.

## Shuningdek qarang

- [`ProgressBar` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- Oxirini aytib boʻlmaydigan ish uchun [Spinner](spinner.md)
- Oqimdan hisobot berish uchun [Hodisalar sikli](../02-event-loop.md)
