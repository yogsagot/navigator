<!-- source: ca0c83f4b971 -->
# StaticText

Տեքստի բլոկ, որը տողադարձվում է և երբեք ստեղնաշարը չի վերցնում՝ Turbo Vision-ի `TStaticText`-ը։ Երկխոսության պատուհանի սեփական խոսքերը գնում են դրա մեջ։ Մակագրությունը, որը պատկանում է կառավարման տարրին և նրան ֆոկուս է տալիս, դրա փոխարեն [Label](label.md) է։

![Ստատիկ տեքստ երկխոսության պատուհանում՝ տողադարձված պարբերություն և կենտրոնացված տող](../../en/widgets/shots/static-text.svg)

## Նշագրման մեջ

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

`StaticText`-ը մեկ շարք բարձր է, եթե այլ բան չի ասված․ տողադարձված տեքստի համար նրան տվեք `height`։

## Python-ում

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

Փոխեք նրա ասածը՝ վերագրելով `text`, և այն կվերանկարվի։

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `text` | `""` | Տեքստը։ Այն կարող է պարունակել նոր տողեր և մեկ `~A~` հատված, որը նկարվում է արագ ստեղնի գույնով։ |
| `align` | `"left"` | `left`, `center` կամ `right`՝ յուրաքանչյուր տողի համար առանձին։ |
| `wrap` | `False` | Վիջեթից երկար տողը տեղափոխում է հաջորդ տող․ անջատված լինելու դեպքում տողը կտրվում է։ |
| `links` | `False` | Տեքստի `http://` կամ `https://` հասցեն գրում է որպես հիպերհղում, որը տերմինալը կարող է բացել։ |

## Տե՛ս նաև

- [`StaticText` գրադարանի տեղեկատուում](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Երկխոսության պատուհաններ և կառավարման տարրեր](../09-dialogs-and-controls.md)
