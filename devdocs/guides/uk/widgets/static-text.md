<!-- source: ca0c83f4b971 -->
# StaticText

Блок тексту, що переноситься і ніколи не бере клавіатуру: `TStaticText` із Turbo Vision. У нього пишуть власні слова діалогу. Надпис, що належить елементу керування й переводить на нього фокус, — це натомість [Label](label.md).

![Статичний текст у діалозі: перенесений абзац і рядок по центру](../../en/widgets/shots/static-text.svg)

## У розмітці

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

`StaticText` має висоту в один рядок, якщо не вказано інше: для тексту з перенесенням задайте йому `height`.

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

Щоб змінити те, що він показує, присвойте `text`; він перемалюється.

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `text` | `""` | Текст. Може містити символи нового рядка й один фрагмент `~A~`, намальований кольором гарячої клавіші. |
| `align` | `"left"` | `left`, `center` або `right`, для кожного рядка окремо. |
| `wrap` | `False` | Переносить рядок, довший за віджет, на наступний; якщо вимкнено, рядок обрізається. |
| `links` | `False` | Пише адресу `http://` чи `https://` у тексті як гіперпосилання, яке може відкрити термінал. |

## Див. також

- [`StaticText` у довіднику бібліотеки](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Діалоги та елементи керування](../09-dialogs-and-controls.md)
