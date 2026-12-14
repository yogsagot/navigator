<!-- source: ff1567019586 -->
# ChoiceLine

Unga yozilmaydigan, faqat tanlanadigan satr: uning matni faqat qatʼiy roʻyxatdan kelishi mumkin, bu roʻyxatni yonidagi
`▐↓▌` tugmasi ochadi. U [InputLine](input-line.md) kabi koʻrinadi va fokusni xuddi shunday oladi, shuning uchun xato
yozish imkonsiz. Koʻpchilik muloqot oynalari undan [ChoiceField](choice-field.md) orqali foydalanadi, u sarlavha va
tugmani qoʻshadi.

![«root» qiymatini saqlayotgan tanlov satri va uning roʻyxatni ochish tugmasi](../../en/widgets/shots/choice-line.svg)

## Belgilashda

Roʻyxat tugmaga tegishli: `choices` berilgan va satrga bogʻlangan `History`:

```nml
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Owner"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~O~wner"
        link: owner

    ChoiceLine:
        id: owner
        x: 11
        y: 2
        width: 24

    History:
        x: 35
        y: 2
        width: 3
        height: 1
        link: owner
        choices: ["root", "daemon", "www-data", "nobody"]
```

## Python da

<!-- shot: 46x10 -->
```python
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=8)
    owner = ChoiceLine(parent=dialog, x=11, y=2, width=24, value="root")
    History(parent=dialog, x=35, y=2, width=3, height=1, link=owner,
            choices=["root", "daemon", "www-data", "nobody"])
    Label(parent=dialog, x=2, y=2, width=8, text="~O~wner", link=owner)
    return dialog
```

`owner.drop()` roʻyxatni koddan ochadi; `owner.value` tanlovning oʻzi.

## Xususiyatlar

`ChoiceLine` [InputLine](input-line.md) xususiyatlariga hech qanday xususiyat qoʻshmaydi: `value` matn, tugmaning
`choices` laridan biri yoki u bilan boshlangʻich berilgan qiymat. Roʻyxat bogʻlangan `History` ning `choices` idir.

## Tugmalar

| Tugma | Nima qiladi |
|---|---|
| Quyidagilardan boshqa istalgan tugma, Enter ham | Roʻyxatni ochadi; bosma belgi tugmasi uning qidiruvini ham boshlaydi, shuning uchun `ro` `root` ga tushadi |
| Tab, Shift+Tab, Esc, Alt+harf | Muloqot oynasiga qoldiriladi |
| Up, Down | Muloqot oynasiga qoldiriladi |

Bosish ham roʻyxatni ochadi; joylashtirish (paste) rad etiladi. Ochilgan roʻyxatda Enter yoki ikki marta bosish
yozuvni oladi, Esc esa satrni avvalgidek qoldiradi.

## Shuningdek qarang

- [`ChoiceLine` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Muloqot oynalari va boshqaruv elementlari](../09-dialogs-and-controls.md)
