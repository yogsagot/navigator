<!-- source: 1cf80c3f3072 -->
# Dialog

ჩარჩოიანი, ცენტრირებული, მოდალური ყუთი ღილაკების მწკრივით და პასუხით: Turbo Vision-ის `TDialog`. ამ ვიტრინის
ყოველი სხვა მართვის ელემენტი ჩვეულებრივ ერთ-ერთ ასეთში ცხოვრობს. დიალოგი არის [Modal](modal.md) ღილაკებით.

![დიალოგი, რომელიც კითხულობს, წაიშალოს თუ არა ფაილი, ღილაკებით Yes და No](../../en/widgets/shots/dialog.svg)

## მარკირებაში

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask before erasing a file.
EraseDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Erase"
    buttons: "yes-no"
    help_topic: "file-operations.md#erase"

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Erase readme.txt?"

    CheckBoxes:
        id: options
        x: 2
        y: 4
        height: 1
        anchors:
            right: 2
        items: ["~W~ipe the contents first"]
```

## Python-ში

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Erase", buttons="yes-no", modal_width=44, modal_height=10)
    StaticText(parent=dialog, x=2, y=2, width=40, text="Erase readme.txt?")
    CheckBoxes(parent=dialog, x=2, y=4, width=40, height=1, items=["~W~ipe the contents first"])
    return dialog
```

## გაშვება და პასუხის წაკითხვა

`execute(app)` აჩვენებს დიალოგს და პასუხს მისი დახურვისას იძლევა. დამმუშავებელი მას არასოდეს ელოდება (await):
ის უშვებს ამოცანას, რომელიც ელოდება, თორემ კადრების ციკლი ჩიხში (deadlock) აღმოჩნდება.

```python
from navkit.widget import Widget
from navml.widgets.dialog.dialog import Dialog


class Files(Widget):
    async def on_erase(self, event) -> bool:
        self.spawn(self._erase())            # start it; do not await it here
        return True

    async def _erase(self) -> None:
        dialog = Dialog(title="Erase", prompt="Erase readme.txt?", buttons="yes-no")
        if await dialog.execute(self.application):
            ...                              # Yes
```

რას პასუხობს, ღილაკების მწკრივზეა დამოკიდებული; OK პასუხობს იმას, რასაც `accept()` აბრუნებს:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `title` | `""` | წარწერა ზედა კიდეზე. |
| `buttons` | `"ok-cancel"` | მწკრივი: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` ან `none`. |
| `prompt` | `""` | ტექსტის ხაზი ღილაკების ზემოთ. |
| `modal_width`, `modal_height` | `50`, `10` | ზომა, რომელსაც ითხოვს; ცენტრირებულია. |
| `first_focus` | `None` | მართვის ელემენტი, რომელზეც კლავიატურა პირველად გადადის. |
| `help_topic` | `""` | რას აჩვენებს F1, სანამ კლავიატურა აქ არის. |
| `closable` | `True` | იხატება თუ არა კუთხე `[■]` და ხურავს თუ არა მას. |
| `close_on_outside_click` | `False` | აუქმებს თუ არა მას დაწკაპუნება მის გარეთ, როგორც Esc. |
| `buttons_row` | საკუთარი | დიალოგის საკუთარი ღილაკები, ტაბულაციის რიგში ბოლოს; საკუთარი ღილაკების ჩამოსათვლელად მიუთითეთ `buttons: "none"`. |

| პასუხი | სტრიქონი |
|---|---|
| `accept()` / `None` | OK / Cancel ან Esc |
| `True` / `False` / `None` | Yes / No / Cancel ან Esc |

## ღილაკები

| ღილაკი | რას აკეთებს |
|---|---|
| Tab, Shift+Tab | შემდეგი ან წინა მართვის ელემენტი; დიალოგის ღილაკები ბოლოს მოდის |
| Alt+ასო | მართვის ელემენტი, რომლის წარწერაც ამ ასოს `~`-ით მონიშნავს |
| Enter | ნაგულისხმევი ღილაკი (OK, Yes) |
| Esc | გაუქმება: დიალოგი პასუხობს `None` |

## იხილეთ აგრეთვე

- [`Dialog` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [დიალოგები და მართვის ელემენტები](../09-dialogs-and-controls.md)
