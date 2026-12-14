<!-- source: ca0c83f4b971 -->
# StaticText

Блок текст, който се пренася на нови редове и никога не взема клавиатурата: `TStaticText` на Turbo Vision. В него
отиват собствените думи на диалоговия прозорец. Надпис, който принадлежи на контрола и ѝ дава фокуса, е вместо това
[Label](label.md).

![Статичен текст в диалогов прозорец: пренесен абзац и центриран ред](../../en/widgets/shots/static-text.svg)

## В маркирането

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

`StaticText` е висок един ред, освен ако не е казано друго: дайте му `height` за пренесен текст.

## В Python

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

Променете това, което казва, като присвоите `text`; той се прерисува.

## Свойства

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `text` | `""` | Текстът. Може да съдържа нови редове и един участък `~A~`, рисуван в цвета на бързия клавиш. |
| `align` | `"left"` | `left`, `center` или `right`, за всеки ред поотделно. |
| `wrap` | `False` | Пренася ред, по-дълъг от уиджета, на следващия; изключено, редът се отрязва. |
| `links` | `False` | Изписва адрес `http://` или `https://` в текста като хипервръзка, която терминалът може да отвори. |

## Вижте също

- [`StaticText` в справочника на библиотеката](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Диалогови прозорци и контроли](../09-dialogs-and-controls.md)
