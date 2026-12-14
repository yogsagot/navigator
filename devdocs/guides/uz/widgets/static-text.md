<!-- source: ca0c83f4b971 -->
# StaticText

Qatorlarga koʻchiriladigan va hech qachon klaviaturani olmaydigan matn bloki: Turbo Vision dagi `TStaticText`.
Muloqot oynasining oʻz soʻzlari unga yoziladi. Boshqaruv elementiga tegishli boʻlgan va unga fokus beradigan sarlavha
esa [Label](label.md) boʻladi.

![Muloqot oynasidagi statik matn: qatorlarga koʻchirilgan xatboshi va markazlangan satr](../../en/widgets/shots/static-text.svg)

## Belgilashda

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

`StaticText` boshqacha aytilmasa, bir qator balandlikda: qatorlarga koʻchiriladigan matn uchun unga `height` bering.

## Python da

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

Uning aytganini `text` ga qiymat berib oʻzgartiring; u qayta chiziladi.

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `text` | `""` | Matn. Unda yangi qator belgilari va tezkor tugma rangida chiziladigan bitta `~A~` qismi boʻlishi mumkin. |
| `align` | `"left"` | `left`, `center` yoki `right`, har bir satr uchun alohida. |
| `wrap` | `False` | Vidjetdan uzun satrni keyingi satrga koʻchiradi; oʻchirilgan boʻlsa, satr qirqiladi. |
| `links` | `False` | Matndagi `http://` yoki `https://` manzilni terminal ocha oladigan giperhavola sifatida yozadi. |

## Shuningdek qarang

- [`StaticText` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Muloqot oynalari va boshqaruv elementlari](../09-dialogs-and-controls.md)
