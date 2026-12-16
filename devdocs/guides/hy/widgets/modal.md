<!-- source: a743ccc0260b -->
# Modal

Ֆիքսված, կենտրոնում տեղադրված, շրջանակով տուփ, որը պահում է ամբողջ մուտքը մինչև փակվելը. այն շրջանակը, վերնագիրը և փակման պատկերակը, որոնք ունի յուրաքանչյուր [Dialog](dialog.md), առանց կոճակների և պատասխանի։ Օգտագործեք այն տուփի համար, որը ինչ-որ բան է ցույց տալիս և հանվում է կոդով, օրինակ՝ «խնդրում ենք սպասել». այն ամենի համար, ինչ հարցնում է, օգտագործեք `Dialog`։

![Մոդալ տուփ, որը հայտնում է, որ գրացուցակ է կարդում](../../en/widgets/shots/modal.svg)

## Նշագրման մեջ

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

Չափը կապված է `modal_width`-ին և `modal_height`-ին, և տուփը կենտրոնացված է. նշանակեք դրանք, երբեք `width` և `height`, այլապես ցույց տալու պահին տուփը կձգվի ամբողջ էկրանով։

## Python-ում

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Մոդալը չունի `execute()`. ցույց տվեք այն հավելվածի `overlay()`-ով և հանեք `close()`-ով։ Քանի դեռ այն էկրանին է, նրանից դուրս ստեղները և սեղմումները ոչ մի տեղ չեն հասնում, իսկ փակվելիս ֆոկուսը վերադառնում է այնտեղ, որտեղ էր։

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `title` | `""` | Կենտրոնում վերևի եզրին, երկու կողմից մեկական բացատով։ |
| `modal_width`, `modal_height` | `50`, `10` | Չափը, որը նա խնդրում է. այն կենտրոնացված է։ |
| `closable` | `True` | Արդյոք `[■]` անկյունը նկարվում է, և դրա վրա սեղմումը փակում է տուփը։ |
| `first_focus` | `None` | Կառավարման տարրը, որին ստեղնաշարը գնում է առաջինը, կամ անցման կարգի առաջինը։ |
| `help_topic` | `""` | Ինչ է ցույց տալիս F1-ը, քանի դեռ ստեղնաշարն այստեղ է։ |

Ոճի հատկություններ՝ `border` (լռելյայն `double`) և `::title` ու `::icon` մասերը։ Մոդալը ստվեր է գցում։

## Ստեղներ

| Ստեղն | Ինչ է անում |
|---|---|
| Alt+տառ | Ակտիվացնում է այն կառավարման տարրը, որի մակագրությունը այդ տառը նշում է `~`-ով |

Tab-ը և Esc-ը [Dialog](dialog.md)-ինն են. մերկ մոդալը դրանք թողնում է իր կառավարման տարրերին։

## Տե՛ս նաև

- [`Modal` գրադարանի տեղեկատուում](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Երկխոսության պատուհաններ և կառավարման տարրեր](../09-dialogs-and-controls.md)
