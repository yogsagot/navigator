<!-- source: ca0c83f4b971 -->
# StaticText

Sətirlərə bölünən və heç vaxt klaviaturanı götürməyən mətn bloku: Turbo Vision-un `TStaticText`-i. Dialoqun öz
sözləri ona yazılır. İdarəetmə elementinə aid olan və onu fokuslayan başlıq isə [Label](label.md)-dir.

![Dialoqda statik mətn: sətirlərə bölünmüş abzas və mərkəzə düzülmüş sətir](../../en/widgets/shots/static-text.svg)

## Nişanlamada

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

`StaticText` başqa cür deyilməyibsə bir sətir hündürlüyündədir: sətirlərə bölünən mətn üçün ona `height` verin.

## Python-da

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

Dediyini `text`-ə qiymət mənimsətməklə dəyişin; o, yenidən çəkilir.

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `text` | `""` | Mətn. O, sətir sonları və qısayol rəngində çəkilən bir `~A~` hissəsi daşıya bilər. |
| `align` | `"left"` | `left`, `center` və ya `right`, hər sətir üçün ayrıca. |
| `wrap` | `False` | Vidcetdən uzun sətri növbəti sətrə keçirir; söndürüldükdə sətir kəsilir. |
| `links` | `False` | Mətndəki `http://` və ya `https://` ünvanını terminalın aça biləcəyi hiperlink kimi yazır. |

## Həmçinin baxın

- [`StaticText` kitabxana arayışında](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Dialoqlar və idarəetmə elementləri](../09-dialogs-and-controls.md)
