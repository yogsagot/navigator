<!-- source: ea6e78e6edaf -->
# DropDown

Tugma muloqot oynasi satri ustiga ochadigan quti: ramkali, soya tashlaydi, muloqot oynasi ustiga modal sifatida
qoʻyiladi va Esc, tanlov yoki undan tashqarida bosish bilan yana yopiladi. Bu siz joylashtiradigan vidjet emas,
balki kutubxonadagi uchta ochiluvchi roʻyxat umumiy foydalanadigan asos -- [HistoryList](history-list.md) (roʻyxat),
[DateButton](date-button.md) ning `Calendar` i (oy) va [TimeButton](time-button.md) ning `TimePicker` i (soat
siferblati) -- hamda oʻzingiz yaratadiganining asosi.

![Muloqot oynasi ustida foydalanuvchilar roʻyxati ochilgan tanlov maydoni](../../en/widgets/shots/drop-down.svg)

## Belgilashda

Ochiluvchi roʻyxat hech qachon eʼlon qilinmaydi: uni ochadigan tugma eʼlon qilinadi. Bu yerda
[ChoiceField](choice-field.md) ning `▐↓▌` tugmasi uning `choices` idan iborat `HistoryList` ni ochadi:

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 11
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody", "backup"]
```

## Python da

<!-- shot: 46x13 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=11)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=36, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody", "backup"]
    owner.value = "www-data"
    dialog.owner = owner
    return dialog
```

`dialog.owner.entry.drop()` uni koddan ochadi, xuddi tugma yoki satrdagi bosish ochgandek.

## Oʻzingizning ochiluvchi roʻyxatingiz

`DropDown` ni u boʻlgan koʻrinishdan keyin aralashtiring (mix in), uni ekran koordinatalarida `pin_rect` bilan
joylashtiring va ilovaning `overlay` iga topshiring. `close()` uni yopadi:

```python
from navkit.widget import Widget
from navml.widgets.dialog.drop_down import DropDown
from navml.widgets.dialog.list_viewer import ListViewer


class ColourList(ListViewer, DropDown):
    """The sixteen colour names, dropped under a line; Enter puts one in it."""

    def __init__(self, line: Widget, **kwargs) -> None:
        super().__init__(**kwargs)
        self.line = line

    async def choose(self) -> bool:
        if self.selected is not None:
            self.line.value = self.selected
        self.close()
        return True


def drop_colours(line: Widget) -> None:
    box = ColourList(line, items=["black", "blue", "green", "cyan"])
    x, y = line.offset()
    box.pin_rect(x + line.x - 1, y + line.y + 1, line.width + 2, 6)
    line.application.overlay(box)
```

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `close_on_outside_click` | `True` | Tashqarida bosish uni Esc kabi yopadimi. |
| `shadow` | `True` | Oyna soyasini tashlaydi (sinf atributi). |

U boshidanoq modal: yopilguncha klaviatura unda qoladi.

## Tugmalar

| Tugma | Nima qiladi |
|---|---|
| Esc | Hech narsa tanlamay yopish |
| Enter, ikki marta bosish | Tanlash (koʻrinishning oʻz `choose()` i) |

Avval koʻrinishning oʻz tugmalari ishlaydi: `HistoryList` strelkalar bilan harakatlanadi va siz yozganingizda
qidiradi.

## Shuningdek qarang

- [`DropDown` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md), [TimeButton](time-button.md)
- [Muloqot oynalari va boshqaruv elementlari](../09-dialogs-and-controls.md)
