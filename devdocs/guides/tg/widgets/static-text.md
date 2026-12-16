<!-- source: ca0c83f4b971 -->
# StaticText

Блоки матн, ки ба сатри нав мегузарад ва ҳеҷ гоҳ клавиатураро намегирад: `TStaticText`-и Turbo Vision. Суханони худи
равзанаи гуфтугӯ дар он навишта мешаванд. Навиштаҷоте, ки ба унсури идоракунӣ тааллуқ дорад ва ба он фокус медиҳад,
ба ҷояш [Label](label.md) аст.

![Матни статикӣ дар равзанаи гуфтугӯ: сарсатри ба сатрҳо гузаронидашуда ва сатри дар марказ](../../en/widgets/shots/static-text.svg)

## Дар нишонагузорӣ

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

`StaticText` як сатр баланд аст, агар чизи дигар нагӯяд: барои матни ба сатрҳо гузаронидашаванда ба он `height`
диҳед.

## Дар Python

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

Он чи мегӯяд, бо таъин кардани `text` иваз кунед; он аз нав кашида мешавад.

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `text` | `""` | Матн. Он метавонад сатрҳои нав ва як қисми `~A~` дошта бошад, ки бо ранги тугмаи тез кашида мешавад. |
| `align` | `"left"` | `left`, `center` ё `right`, барои ҳар сатр алоҳида. |
| `wrap` | `False` | Сатри аз виҷет дарозтарро ба сатри навбатӣ мегузаронад; хомӯш бошад, сатр бурида мешавад. |
| `links` | `False` | Суроғаи `http://` ё `https://`-ро дар матн ҳамчун истинод менависад, ки терминал онро кушода метавонад. |

## Инчунин нигаред

- [`StaticText` дар маълумотномаи китобхона](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Равзанаҳои гуфтугӯ ва унсурҳои идоракунӣ](../09-dialogs-and-controls.md)
