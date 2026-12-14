<!-- source: b45439e2b546 -->
# Spinner

Ish davom etayotganda aylanib turadigan bitta katak: oxirini oldindan aytib boʻlmaydigan ish uchun, shunda
*Reading file* deb turgan quti qotib qolgan dasturga oʻxshamaydi. U ekranda turgan ekan, har `interval`
millisekundda oʻz-oʻzidan keyingi kadrga oʻtadi.

![Faylni oʻqiyotgan quti, xabari yonida spinner aylanmoqda](../../en/widgets/shots/spinner.svg)

## Belgilashda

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

## Python da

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

U oʻrnatilganda (mount) aylana boshlaydi va olib tashlanganda toʻxtaydi: qoʻlda ishga tushirish yoki toʻxtatish
kerak emas. Uni toʻxtatib qoʻyish uchun `interval` ga `0` bering yoki ish tugagach uni yashiring (`visible`).

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `interval` | `100` | Kadrlar orasidagi millisekundlar; `0` yoki undan kam boʻlsa, toʻxtab turadi. |
| `frame` | `0` | Qaysi kadr koʻrsatilmoqda; u cheksiz oshib boradi, katak esa uni toʻplam uzunligi boʻyicha modul olib koʻrsatadi. |

| Uslub xususiyati | Standart | Nima u |
|---|---|---|
| `frames` | `auto` | U navbatma-navbat koʻrsatadigan belgilar: `auto` va `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) yoki `ascii`. |

Uning oʻz qiymatlari kalit soʻzli argument sifatida berilmaydi, balki yaratilgandan keyin tayinlanadi
(`spinner.interval = 0`).

## Shuningdek qarang

- [`Spinner` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) -- uzunligi maʼlum boʻlgan ish uchun
- [Timer](timer.md), u xuddi shu soat boʻyicha ishlaydi
