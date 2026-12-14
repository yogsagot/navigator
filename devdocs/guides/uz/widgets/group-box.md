<!-- source: 9e5d10a7bc22 -->
# GroupBox

Bogʻliq boshqaruv elementlari atrofidagi sarlavhali yakka ramka, DOS Navigator ning *Tizim maʼlumoti* oynasi oʻz
qutilarini chizgani kabi: Turbo Vision ning yuqori qatorida yorligʻi bor ramkali koʻrinishi. U hech qachon
klaviaturani olmaydi; uni ichidagi boshqaruv elementlari oladi.

![Ikki bayroqcha atrofidagi Options sarlavhali guruh qutisi](../../en/widgets/shots/group-box.svg)

## Belgilashda

Bola vidjetlar qutining oʻz koordinatalarida joylashtiriladi; ramka har tomonda tashqi qator va ustunni egallaydi,
shuning uchun birinchi boʻsh katak `x: 1`, `y: 1`.

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox

#: Choose how to search.
SearchDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Search"

    GroupBox:
        x: 2
        y: 2
        height: 4
        anchors:
            right: 2
        title: "~O~ptions"

        CheckBoxes:
            id: options
            x: 1
            y: 1
            height: 2
            anchors:
                right: 1
            items: ["~C~ase sensitive", "~W~hole words"]
```

## Python da

<!-- shot: 44x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=40, modal_height=10)
    box = GroupBox(parent=dialog, x=2, y=2, width=36, height=4, title="~O~ptions")
    CheckBoxes(parent=box, x=1, y=1, width=34, height=2, items=["~C~ase sensitive", "~W~hole words"])
    return dialog
```

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `title` | `""` | Yuqori chetdagi sarlavha, ikki katak ichkarida, ikki tomonida boʻsh joy bilan; `~A~` qismi tezkor tugma rangida chiziladi. Boʻsh boʻlsa: sarlavha yoʻq. |

| Uslub xususiyati | Standart | Nima u |
|---|---|---|
| `border` | `single` | Ramka belgilari: quti belgilar toʻplamlaridan biri (`single`, `double`...). |

Uning qismlari `title` va `shortcut`: uslublar jadvali ular orqali sarlavhani va uning belgilangan harfini
ranglaydi.

## Shuningdek qarang

- [`GroupBox` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Uslublar jadvallari](../06-stylesheets.md)
