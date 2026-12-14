<!-- source: ca0c83f4b971 -->
# StaticText

Satır kaydıran ve klavyeyi hiçbir zaman almayan bir metin bloğu: Turbo Vision'ın `TStaticText`'i. Bir iletişim kutusunun kendi sözleri buna konur. Bir denetim öğesine ait olan ve onu odaklayan bir başlık ise bir [Label](label.md)'dır.

![Bir iletişim kutusunda durağan metin: kaydırılmış bir paragraf ve ortalanmış bir satır](../../en/widgets/shots/static-text.svg)

## İşaretleme dilinde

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

`StaticText` aksi söylenmedikçe bir satır yüksekliğindedir: kaydırılan metin için ona bir `height` verin.

## Python'da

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

Söylediğini `text`'e atama yaparak değiştirin; yeniden çizilir.

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `text` | `""` | Metin. Satır sonları ve kısayol renginde çizilen bir `~A~` dizisi içerebilir. |
| `align` | `"left"` | `left`, `center` ya da `right`, her satır için ayrı ayrı. |
| `wrap` | `False` | Widget'tan uzun bir satırı sonrakine kaydırır; kapalıysa satır kırpılır. |
| `links` | `False` | Metindeki bir `http://` ya da `https://` adresini terminalin açabileceği bir köprü olarak yazar. |

## Ayrıca bakınız

- [`StaticText`, kütüphane başvurusunda](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [İletişim kutuları ve denetim öğeleri](../09-dialogs-and-controls.md)
