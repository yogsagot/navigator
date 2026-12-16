<!-- source: ff1567019586 -->
# ChoiceLine

Бичиж оруулдаггүй, зөвхөн сонгож оруулдаг мөр: түүний текст зөвхөн тогтмол жагсаалтаас ирэх бөгөөд тэр жагсаалтыг хажууд нь буй `▐↓▌` товч унжуулна. Харагдах байдал болон фокус авах нь [InputLine](input-line.md)-тэй адил тул алдаатай бичих боломжгүй. Ихэнх харилцах цонх үүнийг бичвэр болон товчийг нэмдэг [ChoiceField](choice-field.md)-ээр дамжуулан ашигладаг.

![«root» агуулсан сонголтын мөр, унжуулах товчтойгоо](../../en/widgets/shots/choice-line.svg)

## Тэмдэглэгээнд

Жагсаалт нь товчинд хамаарна: `choices` өгөгдсөн, мөртэй холбогдсон `History`:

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

## Python-д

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

`owner.drop()` жагсаалтыг кодоос унжуулна; `owner.value` бол сонголт.

## Шинж чанарууд

`ChoiceLine` нь [InputLine](input-line.md)-ий шинж чанарууд дээр юу ч нэмэхгүй: `value` бол текст, товчны `choices`-ийн нэг эсвэл анх тавьсан утга. Жагсаалт бол холбогдсон `History`-ийн `choices`.

## Товчнууд

| Товч | Юу хийдэг |
|---|---|
| Доорхоос бусад ямар ч товч, Enter-ийг оруулаад | Жагсаалтыг унжуулна; хэвлэгдэх товч мөн түүний хайлтыг эхлүүлнэ, тиймээс `ro` нь `root` дээр очно |
| Tab, Shift+Tab, Esc, Alt+үсэг | Харилцах цонхонд дамжуулна |
| Up, Down | Харилцах цонхонд дамжуулна |

Хулганаар дарахад мөн жагсаалт унжина; буулгах (paste) үйлдлийг хүлээж авахгүй. Унжсан жагсаалтад Enter эсвэл давхар дарах нь тухайн мөрийг авч, Esc нь мөрийг байсан хэвээр нь үлдээнэ.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `ChoiceLine`](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Харилцах цонх ба удирдлагын элементүүд](../09-dialogs-and-controls.md)
