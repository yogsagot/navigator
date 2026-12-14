<!-- source: 712ab3f62a2c -->
# HistoryList

Avval terilgan qatorlar roʻyxati, uni kiritish satri yonidagi `▐↓▌` tugmasi satr ustida ochadi: Turbo Vision ning
`THistory` va `THistoryWindow` i. Siz tugmani -- `History` ni -- joylashtirasiz; roʻyxat, `HistoryList`, uning
ochadigan narsasi. Bir xil `history_id` ni nomlaydigan har bir tugma bitta roʻyxatdan umumiy foydalanadi, u
seanslar oraligʻida maʼlumotlar bazasida saqlanadi.

![Tarixi satr ustida ochilgan "Find" muloqot oynasi, kursor ikkinchi yozuvda](../../en/widgets/shots/history-list.svg)

## Belgilashda

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask what to look for, offering what was looked for before.
FindDialog(Dialog):
    modal_width: 44
    modal_height: 12
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~T~ext to find"
        link: text

    InputLine:
        id: text
        x: 3
        y: 3
        anchors:
            right: 6

    History:
        link: text
        history_id: "find"
        y: 3
        width: 3
        anchors:
            right: 3
```

Tugma oʻz satridan darhol keyin keladi va satrni `link` bilan nomlaydi. [Field](field.md) -- bu bitta vidjetdagi
sarlavha, satr va shu tugma: maydonga `history_id: "find"` yozishning oʻzi kifoya.

## Python da

<!-- shot: 48x14 -->
```python
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    for earlier in ("TODO", "def render", "class Widget", "import asyncio"):
        HISTORY.add("find", earlier)          # newest first: "import asyncio" on top
    dialog = Dialog(title="Find", modal_width=44, modal_height=12)
    text = InputLine(parent=dialog, x=3, y=3, width=35, value="on_key")
    Label(parent=dialog, x=2, y=2, width=20, text="~T~ext to find", link=text)
    History(parent=dialog, x=38, y=3, width=3, link=text, history_id="find")
    return dialog
```

`HISTORY` -- har bir tugma foydalanadigan ombor: `add(id, text)` qatorni eng tepaga qoʻyadi (roʻyxat yigirmatasini
saqlaydi, eng yangisi birinchi), `entries(id)` bittasini qaytarib oʻqiydi, `remove` va `clear` unutadi. Rasmdagi
roʻyxatni `History.open()` ochgan, xuddi satrda Down bosilgandagidek. U avval satrning oʻz `on_key` ini yozib qoʻygan,
shuning uchun roʻyxat ikkinchi yozuvda -- undan oldingisida -- ochiladi.

Terilgan narsani eslab qolish uchun boshqa hech narsa qilish shart emas: muloqot oynasini qabul qilish tarixi bor
har bir satrni yozib qoʻyadi, uni bekor qilish esa hech narsa yozmaydi. Buni oʻzingiz qilish uchun `button.record()`
ni chaqiring.

### Buning oʻrniga qatʼiy roʻyxat

`choices` berilgan tugma tarix oʻrniga ularni ochadi: dastur uzatadigan roʻyxat, masalan, faylni berish mumkin
boʻlgan foydalanuvchilar. U hech narsa yozmaydi, satrda allaqachon turgan yozuvda ochiladi va terish uning boʻyicha
qidiradi.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Xususiyatlar

`History`, tugma:

| Xususiyat | Standart | Nima u |
|---|---|---|
| `link` | `None` | Matnini eslab qoladigan va almashtiradigan [InputLine](input-line.md). |
| `history_id` | `""` | Qaysi roʻyxat; bir xil id ni nomlaydigan har bir tugma undan umumiy foydalanadi. |
| `choices` | `[]` | Boʻsh boʻlmaganda tarix oʻrniga ochiladigan qatʼiy roʻyxat. |

`store` -- u oʻqiydigan `HistoryStore`, dastur boshqasini uzatmasa, `HISTORY`. U ochadigan `HistoryList` -- satrdan
har ikki tomonda bir ustun kengroq va sakkiz qator balandlikdagi [ListViewer](list-viewer.md), muloqot oynasi
chegarasida kesiladi.

## Hodisalar va tugmalar

| Tugma | Nima qiladi |
|---|---|
| Satrda Down yoki `▐↓▌` ni bosish | Satrni yozib qoʻyadi va roʻyxatni ochadi |
| Enter, ikki marta bosish | Yozuvni satrga butunlay tanlangan holda qoʻyadi, shunda terish uni almashtiradi |
| Esc | Roʻyxatni yopadi; satr avvalgidek qoladi |
| Del | Kursor ostidagi yozuvni unutadi (faqat tarixda) |
| Terish | `choices` roʻyxati boʻyicha qidiradi: shunday boshlanadigan birinchi yozuv |

## Shuningdek qarang

- [`History` va `HistoryList` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Maʼlumotlar bazasi](../12-database.md)
