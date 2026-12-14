<!-- source: b17231b80132 -->
# Label

Yanındaki denetim öğesine ait bir başlık: Turbo Vision'ın `TLabel`'ı. İşaretli harfi ya da ona bir tıklama, klavyeyi `link`'inin adlandırdığı denetim öğesine taşır; o denetim öğesi klavyeye sahipken de etiket vurgulanır.

![Bir iletişim kutusunda iki giriş satırının yanında iki etiket](../../en/widgets/shots/label.svg)

## İşaretleme dilinde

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

`link`, aynı belgeden bir `id` alır. Yan yana bir başlık ve satırı, kendine ait bir widget'ı olacak kadar yaygındır: [Field](field.md).

## Python'da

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

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `text` | `""` | Başlık; içinde ona ulaştıran harfi gösteren tek bir `~A~` dizisi bulunur. |
| `align` | `"left"` | `left`, `center` ya da `right`. |
| `link` | `None` | Bu başlığın ait olduğu denetim öğesi; işaretlemede, aynı belgeden bir `id`. |

## Tuşlar

| Tuş | Ne yapar |
|---|---|
| Alt+harf | Klavyeyi bağlı denetim öğesine taşır; harf, `~`'nin işaretlediği harftir |

Etikete bir tıklama da aynısını yapar. Etiketin kendisi klavyeyi hiçbir zaman almaz.

## Ayrıca bakınız

- [`Label`, kütüphane başvurusunda](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [İletişim kutuları ve denetim öğeleri](../09-dialogs-and-controls.md)
