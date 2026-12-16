<!-- source: b17231b80132 -->
# Label

Хажууд байгаа удирдлагын элементэд харьяалагдах бичвэр: Turbo Vision-ий `TLabel`. Түүний тэмдэглэсэн үсэг эсвэл түүн
дээр хулганаар дарах нь `link`-ийн нэрлэсэн удирдлагын элементэд гарыг шилжүүлэх ба тэр элемент гарыг барьж байх
хугацаанд бичвэр тодорч харагдана.

![Харилцах цонх дахь хоёр оролтын мөрийн хажууд хоёр бичвэр](../../en/widgets/shots/label.svg)

## Тэмдэглэгээнд

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a user and a host.
LoginDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Log in"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~U~ser"
        link: user

    InputLine:
        id: user
        x: 11
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 8
        text: "~H~ost"
        link: host

    InputLine:
        id: host
        x: 11
        y: 4
        anchors:
            right: 2
```

`link` нь ижил баримтын `id`-г авна. Бичвэр ба мөр хоёр зэрэгцэн байх нь элбэг тул өөрийн виджеттэй: [Field](field.md).

## Python-д

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Log in", modal_width=40, modal_height=10)
    user = InputLine(parent=dialog, x=11, y=2, width=27, value="juris")
    host = InputLine(parent=dialog, x=11, y=4, width=27)
    Label(parent=dialog, x=2, y=2, width=8, text="~U~ser", link=user)
    Label(parent=dialog, x=2, y=4, width=8, text="~H~ost", link=host)
    return dialog
```

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `text` | `""` | Бичвэр; түүнд хүргэдэг үсгийг тэмдэглэсэн нэг `~A~` хэсэгтэй. |
| `align` | `"left"` | `left`, `center` эсвэл `right`. |
| `link` | `None` | Энэ бичвэрийн харьяалагдах удирдлагын элемент; тэмдэглэгээнд ижил баримтын `id`. |

## Товчнууд

| Товч | Юу хийдэг |
|---|---|
| Alt+үсэг | Холбосон удирдлагын элементэд гарыг шилжүүлнэ; үсэг нь `~`-ээр тэмдэглэсэн үсэг |

Бичвэр дээр хулганаар дарах нь мөн адил. Бичвэр өөрөө гарыг хэзээ ч авдаггүй.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `Label`](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Харилцах цонх ба удирдлагын элементүүд](../09-dialogs-and-controls.md)
