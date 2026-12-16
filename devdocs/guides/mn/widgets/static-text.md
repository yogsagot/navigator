<!-- source: ca0c83f4b971 -->
# StaticText

Мөр шилжүүлдэг, хэзээ ч гарыг авдаггүй текстийн блок: Turbo Vision-ий `TStaticText`. Харилцах цонхны өөрийн үгс үүнд орно. Удирдлагын элементэд хамаарч, түүнд фокус өгдөг бичвэр бол оронд нь [Label](label.md) байна.

![Харилцах цонх дахь статик текст: мөр шилжүүлсэн догол мөр ба голлуулсан мөр](../../en/widgets/shots/static-text.svg)

## Тэмдэглэгээнд

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Say what the program is.
AboutDialog(Dialog):
    modal_width: 46
    modal_height: 12
    title: "About"
    buttons: "ok"

    StaticText:
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        wrap: True
        text: "A two-panel file manager for POSIX terminals, in the manner of DOS Navigator."

    StaticText:
        x: 2
        y: 6
        anchors:
            right: 2
        align: "center"
        links: True
        text: "https://github.com/yogsagot/navigator"
```

`StaticText` өөрөөр заагаагүй бол нэг мөр өндөртэй: мөр шилжүүлэх текстэд `height` өгнө үү.

## Python-д

<!-- shot: 52x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="About", buttons="ok", modal_width=46, modal_height=12)
    StaticText(parent=dialog, x=2, y=2, width=42, height=3, wrap=True,
               text="A two-panel file manager for POSIX terminals, in the manner of DOS Navigator.")
    StaticText(parent=dialog, x=2, y=6, width=42, align="center", links=True,
               text="https://github.com/yogsagot/navigator")
    return dialog
```

Хэлж буй зүйлийг нь `text`-д утга оноож өөрчилнө; тэр дахин зурагдана.

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `text` | `""` | Текст. Мөр шилжүүлэх тэмдэгт болон товчлолын өнгөөр зурагдах нэг `~A~` хэсгийг агуулж болно. |
| `align` | `"left"` | `left`, `center` эсвэл `right`, мөр бүрт тусад нь. |
| `wrap` | `False` | Виджетээс урт мөрийг дараагийн мөр рүү шилжүүлнэ; унтраалттай бол мөр тайрагдана. |
| `links` | `False` | Текст дэх `http://` эсвэл `https://` хаягийг терминалын нээж чадах гипер холбоос болгон бичнэ. |

## Мөн үзнэ үү

- [Сангийн лавлах дахь `StaticText`](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Харилцах цонх ба удирдлагын элементүүд](../09-dialogs-and-controls.md)
