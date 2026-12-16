<!-- source: ca0c83f4b971 -->
# StaticText

Саптары ташымалданган жана эч качан клавиатураны албаган текст блогу: Turbo Vision'дун `TStaticText`'и. Диалогдун өз
сөздөрү ага жазылат. Башкаруу элементине таандык жана ага фокус берген аталыш болсо, анын ордуна [Label](label.md).

![Диалогдогу статикалык текст: ташымалданган абзац жана ортого тегизделген сап](../../en/widgets/shots/static-text.svg)

## Белгилөөдө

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

`StaticText` башкача айтылбаса бир сап бийик: ташымалданган текст үчүн ага `height` бериңиз.

## Python'до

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

Анын айтканын `text`'ке маани ыйгаруу менен өзгөртүңүз; ал кайра тартылат.

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `text` | `""` | Текст. Анда жаңы саптар жана тез баскычтын түсү менен тартылуучу бир `~A~` бөлүгү болушу мүмкүн. |
| `align` | `"left"` | `left`, `center` же `right`, ар бир сап үчүн өзүнчө. |
| `wrap` | `False` | Виджеттен узун сапты кийинки сапка ташымалдайт; өчүк болсо, сап кесилет. |
| `links` | `False` | Тексттеги `http://` же `https://` дарегин терминал ача ала турган гипершилтеме катары жазат. |

## Ошондой эле караңыз

- [`StaticText` китепкананын маалымдамасында](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Диалогдор жана башкаруу элементтери](../09-dialogs-and-controls.md)
