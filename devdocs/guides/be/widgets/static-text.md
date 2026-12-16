<!-- source: ca0c83f4b971 -->
# StaticText

Блок тэксту, які пераносіцца па радках і ніколі не бярэ клавіятуру: `TStaticText` з Turbo Vision. Уласныя словы дыялогу пішуцца ў ім. Подпіс, які належыць элементу кіравання і перадае яму фокус, — гэта [Label](label.md).

![Статычны тэкст у дыялогу: абзац з пераносамі і радок па цэнтры](../../en/widgets/shots/static-text.svg)

## У разметцы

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

`StaticText` мае вышыню ў адзін радок, калі не сказана іншае: для тэксту з пераносамі задайце яму `height`.

## У Python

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

Каб змяніць тое, што ён кажа, прысвойце `text`; ён перамалюецца.

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `text` | `""` | Тэкст. Можа ўтрымліваць пераводы радкоў і адзін урывак `~A~`, які малюецца колерам гарачай клавішы. |
| `align` | `"left"` | `left`, `center` або `right`, для кожнага радка асобна. |
| `wrap` | `False` | Пераносіць радок, даўжэйшы за віджэт, на наступны; калі выключана, радок абразаецца. |
| `links` | `False` | Піша адрас `http://` або `https://` у тэксце як гіперспасылку, якую тэрмінал можа адкрыць. |

## Глядзіце таксама

- [`StaticText` у даведніку па бібліятэцы](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Дыялогі і элементы кіравання](../09-dialogs-and-controls.md)
