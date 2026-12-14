<!-- source: 6d035ea79436 -->
# RadioButtons

Ulardan aynan bittasi tanlanadigan tanlovlar ustuni: Turbo Vision ning `TRadioButtons` i. Uning `value` si
tanlanganining indeksi. Bu ham [Cluster](cluster.md), xuddi [CheckBoxes](check-boxes.md) kabi.

![Muloqot oynasidagi uchta radio tugma, ikkinchisi tanlangan](../../en/widgets/shots/radio-buttons.svg)

## Belgilashda

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: How to sort.
SortDialog(Dialog):
    modal_width: 36
    modal_height: 10
    title: "Sort"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~ort by"
        link: order

    RadioButtons:
        id: order
        x: 13
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["~N~ame", "Si~z~e", "~D~ate"]
```

## Python da

<!-- shot: 42x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons


def example() -> Dialog:
    dialog = Dialog(title="Sort", modal_width=36, modal_height=10)
    order = RadioButtons(parent=dialog, x=13, y=2, width=21, height=3,
                         items=["~N~ame", "Si~z~e", "~D~ate"], value=1)
    Label(parent=dialog, x=2, y=2, width=10, text="~S~ort by", link=order)
    return dialog
```

Javobni indeks yoki uning sarlavhasi sifatida oʻqing:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `items` | `[]` | Sarlavhalar, har biri ixtiyoriy `~A~` harfi bilan. |
| `value` | `0` | Tanlangan elementning indeksi. |
| `sel` | `0` | Klaviatura turgan element; bu yerda uni siljitish elementni ham tanlaydi. |
| `enable_mask` | `-1` | Tanlanishi mumkin boʻlgan elementlar, har biriga bir bit; tozalangan bit elementni kulrang qiladi. |
| `tooltips` | `[]` | Har bir elementning maslahati, `items` bilan bir tartibda. |
| `choice` | | Tanlangan sarlavha, `~` belgisisiz (faqat oʻqish uchun). |

`height` sigʻdira oladigandan koʻp qatorlar keyingi ustunda davom etadi.

## Tugmalar

| Tugma | Nima qiladi |
|---|---|
| Up, Down, Home, End | Harakatlanish va borilgan elementni tanlash |
| Left, Right | Keyingi ustun, agar ustunlar bir nechta boʻlsa |
| Space | Elementni tanlash |
| Alt+harf, harf | Sarlavhasida shu harf belgilangan elementni tanlash |

Bosish koʻrsatkich ostidagi elementni tanlaydi.

## Shuningdek qarang

- [`RadioButtons` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Muloqot oynalari va boshqaruv elementlari](../09-dialogs-and-controls.md)
