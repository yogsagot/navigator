<!-- source: ca0c83f4b971 -->
# StaticText

Блок текста, который переносится по словам и никогда не получает клавиатуру: `TStaticText` из Turbo Vision. В него
идут собственные слова диалога. Подпись, которая принадлежит элементу управления и передаёт ему фокус, — это
[Label](label.md).

![Статический текст в диалоге: абзац с переносом строк и строка по центру](../../en/widgets/shots/static-text.svg)

## В разметке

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

`StaticText` высотой в одну строку, если не сказано иначе: для текста с переносом задайте ему `height`.

## На Python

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

Чтобы изменить текст, присвойте `text`; виджет перерисуется.

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `text` | `""` | Текст. Может содержать переводы строк и один участок `~A~`, нарисованный цветом быстрой клавиши. |
| `align` | `"left"` | `left`, `center` или `right`, для каждой строки отдельно. |
| `wrap` | `False` | Переносит строку, которая длиннее виджета, на следующую; если выключено, строка обрезается. |
| `links` | `False` | Делает адрес `http://` или `https://` в тексте гиперссылкой, которую может открыть терминал. |

## См. также

- [`StaticText` в справочнике по библиотеке](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Диалоги и элементы управления](../09-dialogs-and-controls.md)
