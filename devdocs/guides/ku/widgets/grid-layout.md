<!-- source: 579f523063ca -->
# GridLayout

Zarok di şaneyên wekhev de, bi hejmareke sabît a stûnan fireh, rêz bi rêz tên tijekirin. Ew bi xwe tiştekî xêz nake:
tenê zarokên xwe bi cih dike, ji ber vê yekê li vir tê nîşandan ku di diyalogekê de klavyeyeke bişkojkan digire.

![Diyalogek bi neh bişkojkan di torê sê bi sê de](../../en/widgets/shots/grid-layout.svg)

## Di nîşankirinê de

Zarok ne `x`, ne `y` û ne mezinahiyê digirin: rêzkirin şaneyekê dide her yekê. Rêzkirin bi xwe wekî her zarokekî
din ê diyalogê tê bicihkirin.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout

#: A keypad.
KeypadDialog(Dialog):
    modal_width: 34
    modal_height: 14
    title: "Keypad"
    buttons: "ok"

    GridLayout:
        id: keys
        x: 2
        y: 2
        width: 30
        height: 8
        columns: 3
        spacing: 1

        Button:
            text: "~7~"
        Button:
            text: "~8~"
        Button:
            text: "~9~"
        Button:
            text: "~4~"
        Button:
            text: "~5~"
        Button:
            text: "~6~"
        Button:
            text: "~1~"
        Button:
            text: "~2~"
        Button:
            text: "~3~"
```

## Di Python-ê de

<!-- shot: 40x16 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout


def example() -> Dialog:
    dialog = Dialog(title="Keypad", buttons="ok", modal_width=34, modal_height=14)
    keys = GridLayout(parent=dialog, x=2, y=2, width=30, height=8, columns=3, spacing=1)
    for digit in "789456123":
        Button(f"~{digit}~", parent=keys)
    return dialog
```

Zarokek ku paşê tê zêdekirin (`keys.add(...)`) an yek ku tê veşartin (`button.visible = False`) yên mayî ji nû ve
rêz dike: zarokekî veşartî şaneyê nagire.

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `columns` | `1` | Di rêzekê de çend şane hene. Ew qas rêz hene ku zarokên xuya hewce dikin. |
| `spacing` | `0` | Şaneyên vala di navbera du stûnan û di navbera du rêzan de. |

Her stûn bi qasî her stûnê din fireh e û her rêz bi qasî her rêzê din bilind e; şaneyên ku ji dabeşkirinê dimînin
diçin stûn û rêzên dawî. Ne span hene û ne jî mezinahiyên ji bo her stûnê, û şîretên `basis` û `grow` yên zarokan
nayên hesibandin.

## Binêre jî

- [`GridLayout` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Diyalog û kontrol](../09-dialogs-and-controls.md#rêzkirin)
