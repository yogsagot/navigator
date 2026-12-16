<!-- source: b17231b80132 -->
# Label

Sernavek ku aîdê kontrola li kêleka xwe ye: `TLabel`-a Turbo Vision-ê. Tîpa wê ya nîşankirî, an tikandina li ser wê,
klavyeyê dixe wê kontrolê ku `link`-a wê navê wê dide, û dema ku klavye di wê kontrolê de ye, ew ronî dibe.

![Du label li kêleka du rêzên têketinê di diyalogekê de](../../en/widgets/shots/label.svg)

## Di nîşankirinê de

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a user and a host.
LoginDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Log in"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~U~ser"
        link: user

    InputLine:
        id: user
        x: 11
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 8
        text: "~H~ost"
        link: host

    InputLine:
        id: host
        x: 11
        y: 4
        anchors:
            right: 2
```

`link` `id`-ekê ji heman belgeyê digire. Sernavek û rêza wê kêlek bi kêlek ewqas berbelav e ku widgeteke wê ya xwe
heye: [Field](field.md).

## Di Python-ê de

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Log in", modal_width=40, modal_height=10)
    user = InputLine(parent=dialog, x=11, y=2, width=27, value="juris")
    host = InputLine(parent=dialog, x=11, y=4, width=27)
    Label(parent=dialog, x=2, y=2, width=8, text="~U~ser", link=user)
    Label(parent=dialog, x=2, y=4, width=8, text="~H~ost", link=host)
    return dialog
```

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `text` | `""` | Sernav, bi yek rêza `~A~` ku tîpa ku digihîje wê nîşan dide. |
| `align` | `"left"` | `left`, `center` an `right`. |
| `link` | `None` | Kontrola ku ev sernav aîdê wê ye; di nîşankirinê de, `id`-ek ji heman belgeyê. |

## Bişkojk

| Bişkojk | Çi dike |
|---|---|
| Alt+tîp | Klavyeyê dixe kontrola girêdayî, tîp ew e ku `~` nîşan dide |

Tikandina li ser label-ê heman tiştî dike. Label bi xwe qet klavyeyê nagire.

## Binêre jî

- [`Label` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Diyalog û kontrol](../09-dialogs-and-controls.md)
