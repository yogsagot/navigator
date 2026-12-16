<!-- source: ca0c83f4b971 -->
# StaticText

Блок текст што се прекршува и никогаш не ја зема тастатурата: `TStaticText` од Turbo Vision. Во него одат сопствените
зборови на дијалогот. Натпис што ѝ припаѓа на контрола и ја фокусира е наместо тоа [Label](label.md).

![Статичен текст во дијалог: прекршен пасус и центриран ред](../../en/widgets/shots/static-text.svg)

## Во јазикот за означување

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

`StaticText` е висок еден ред, освен ако не каже поинаку: дајте му `height` за прекршен текст.

## Во Python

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

Променете го она што го кажува со доделување на `text`; повторно се исцртува.

## Својства

| Својство | Основно | Што е |
|---|---|---|
| `text` | `""` | Текстот. Може да содржи нови редови и една низа `~A~`, исцртана во бојата за кратенка. |
| `align` | `"left"` | `left`, `center` или `right`, за секој ред посебно. |
| `wrap` | `False` | Ред подолг од виџетот го прекршува во следниот; исклучено, редот се отсекува. |
| `links` | `False` | Адреса `http://` или `https://` во текстот ја запишува како хиперврска што терминалот може да ја отвори. |

## Видете исто така

- [`StaticText` во референцата за библиотеката](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Дијалози и контроли](../09-dialogs-and-controls.md)
