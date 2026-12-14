<!-- source: ca0c83f4b971 -->
# StaticText

Жолдары тасымалданатын және ешқашан пернетақтаны алмайтын мәтін блогы: Turbo Vision-ның `TStaticText`-і. Диалог терезесінің өз сөздері осыған жазылады. Басқару элементіне тиесілі және оған фокусты беретін жазу -- оның орнына [Label](label.md).

![Диалог терезесіндегі статикалық мәтін: тасымалданған абзац және ортаға қойылған жол](../../en/widgets/shots/static-text.svg)

## Белгілеуде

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

`StaticText` басқаша айтылмаса, бір жол биіктігінде болады: тасымалданатын мәтін үшін оған `height` беріңіз.

## Python-да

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

Оның айтатынын `text` мәнін меншіктеу арқылы өзгертіңіз; ол қайта сызылады.

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `text` | `""` | Мәтін. Онда жол ауыстыру таңбалары және жылдам перне түсімен сызылатын бір `~A~` бөлігі болуы мүмкін. |
| `align` | `"left"` | `left`, `center` немесе `right`, әр жол үшін жеке. |
| `wrap` | `False` | Виджеттен ұзын жолды келесі жолға тасымалдайды; өшірулі болса, жол қиылады. |
| `links` | `False` | Мәтіндегі `http://` немесе `https://` мекенжайын терминал аша алатын гиперсілтеме ретінде жазады. |

## Сондай-ақ қараңыз

- [`StaticText` кітапхана анықтамалығында](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Диалог терезелері және басқару элементтері](../09-dialogs-and-controls.md)
