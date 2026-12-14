<!-- source: 9c2100ae9b4a -->
# Tooltip

Vidjetning `tooltip` i koʻrsatiladigan quti: sichqoncha maslahati bor vidjet ustida toʻxtab turganda navkit uni
koʻrsatkich yonida chiqaradi va keyingi kiritishda olib tashlaydi. Shift+F11 klaviatura turgan joyning maslahatini
koʻrsatadi: toʻxtab turgan koʻrsatkich haqida xabar bermaydigan terminal uchun va sichqonchaga qoʻl choʻzmaydigan
kishi uchun. Matnni siz berasiz; qutini ilova yaratadi.

![Ikkinchi bayroqchasi fokusda boʻlgan muloqot oynasi, uning maslahati ostida koʻrsatilgan](../../en/widgets/shots/tooltip.svg)

## Belgilashda

`tooltip` har bir vidjetning xususiyati, shuning uchun vidjet qayerda eʼlon qilinmasin, u bitta qator:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

Guruh (cluster) har bir band uchun bitta maslahat oladi (`tooltips`); maslahati yoʻq band guruhning oʻz `tooltip` ini
koʻrsatadi. Maslahati yoʻq vidjet maslahati bor eng yaqin ajdod vidjet aytganini koʻrsatadi.

## Python da

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

Rasmda ikkinchi bayroqchada Shift+F11 bosilgan: `app.show_focus_tooltip()` koddan xuddi shuni qiladi. Bir nechta
narsani chizadigan vidjet `tooltip_at(x, y)` ni qayta belgilab, joyga qarab javob beradi va ular orasida klaviatura
qayerdaligini `tooltip_anchor()` bilan aytadi:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Maslahatdagi tugmalar

Oddiy satr qanday boʻlsa, shundayligicha, tildalari bilan koʻrsatiladi, shuning uchun yoʻlni hech qachon
ekranlash kerak emas. Tugmani maslahatning `key` rangida ajratib koʻrsatish uchun matnni `with_keys` bilan quring,
u uni `Markup` ga aylantiradi:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Xususiyatlar

| Istalgan vidjetda | Nima u |
|---|---|
| `tooltip` | Sichqoncha uning ustida toʻxtab turganda koʻrsatiladigan narsa; hech narsa uchun `""`. |
| `tooltip_passes` | Oʻzining maslahati boʻlmasa, ajdodlariga javob berishga ruxsat beradimi. Roʻyxatning aylantirish satrida `False`. |
| `tooltip_at(x, y)` | Oʻz koordinatalaridagi nuqtadagi maslahat: qayta belgilanmagan boʻlsa, `tooltip`. |
| `tooltip_anchor()` | Shift+F11 uchun undagi klaviatura joyi: karet, aks holda burchak. |

| Ilovada | Nima u |
|---|---|
| `tooltip_delay` | Quti chiqishidan oldin koʻrsatkich toʻxtab turadigan millisoniyalar. |
| `show_focus_tooltip()` | Klaviaturaning maslahatini hozir koʻrsatadi; maslahat yoʻq joyda `False`. |

`Tooltip` vidjetining oʻzida `text` (har bir `\n` uchun bitta satr) va `anchor`, koʻrsatkichning katagi bor. U oʻzini
langardan bir katak pastga va oʻngga joylashtiradi, chetdan oshib ketadigan joyda esa uning chapiga yoki ustiga, va
ekrandan keng satrlarni koʻchiradi. Uning `::key` qismi `Markup` da nomlangan tugmalarni ranglaydi.

## Shuningdek qarang

- [`Tooltip` kutubxona maʼlumotnomasida](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), oʻzi yoʻqoladigan quti
- [Widget](widget.md), `tooltip` shu yerda eʼlon qilingan
