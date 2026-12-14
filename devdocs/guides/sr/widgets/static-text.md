<!-- source: ca0c83f4b971 -->
# StaticText

Блок текста који се прелама и никада не прима тастатуру: `TStaticText` из Turbo Vision-а. У њега иду речи самог
дијалога. Натпис који припада контроли и даје јој фокус је уместо тога [Label](label.md).

![Статички текст у дијалогу: преломљен пасус и центриран ред](../../en/widgets/shots/static-text.svg)

## У означавању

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

`StaticText` је висок један ред, осим ако не каже другачије: дајте му `height` за преломљени текст.

## У Python-у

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

Промените оно што пише додељивањем `text`; поново се исцртава.

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `text` | `""` | Текст. Може да садржи преломе редова и један низ `~A~`, исцртан бојом пречице. |
| `align` | `"left"` | `left`, `center` или `right`, за сваки ред посебно. |
| `wrap` | `False` | Ред дужи од виџета прелама у следећи; искључено, ред се одсеца. |
| `links` | `False` | Адресу `http://` или `https://` у тексту исписује као хипервезу коју терминал може да отвори. |

## Видети такође

- [`StaticText` у референтном приручнику библиотеке](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Дијалози и контроле](../09-dialogs-and-controls.md)
