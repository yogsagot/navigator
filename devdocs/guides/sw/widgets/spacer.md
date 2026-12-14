<!-- source: 150e2eb92d86 -->
# Spacer

Nafasi tupu: wijeti inayojaza eneo lake kwa rangi yake ya usuli na hakuna kingine. Katika muundo huchukua nafasi iliyobaki, ikiwasukuma majirani zake mbali. Hapa huweka *Help* upande wa kushoto wa safu ya vitufe na *OK* na *Cancel* upande wa kulia.

![Kisanduku cha mazungumzo ambacho vitufe vyake vimesimama mbali: Help upande wa kushoto, OK na Cancel upande wa kulia](../../en/widgets/shots/spacer.svg)

## Katika markup

Vitufe huomba upana wao (`basis`) na hakuna sehemu ya kilichobaki (`grow: 0`); spacer haisemi chochote, kwa hiyo hukua.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer

#: Buttons of its own, apart.
SaveDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Save"
    buttons: "none"

    StaticText:
        x: 2
        y: 2
        width: 46
        text: "Save the changes to readme.txt?"

    HorizontalLayout:
        x: 2
        y: 4
        width: 46
        height: 2
        spacing: 1

        Button:
            text: "~H~elp"
            style:
                basis: 10
                grow: 0
        Spacer:
        Button:
            text: "~O~K"
            default: True
            style:
                basis: 10
                grow: 0
        Button:
            text: "~C~ancel"
            style:
                basis: 10
                grow: 0
```

## Katika Python

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer


def example() -> Dialog:
    dialog = Dialog(title="Save", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="Save the changes to readme.txt?")
    row = HorizontalLayout(parent=dialog, x=2, y=4, width=46, height=2, spacing=1)
    for caption in ("~H~elp", None, "~O~K", "~C~ancel"):
        if caption is None:
            Spacer(parent=row)                       # grows: the room between
        else:
            button = Button(caption, parent=row, default=caption == "~O~K")
            button.merge_style({"basis": 10, "grow": 0})
    return dialog
```

## Sifa

Hakuna zake yenyewe. Huchorwa kwa rangi ya usuli ya mtindo wake ulioamuliwa, kwa hiyo kanuni ya laha au `inline_style` inaweza kuipaka rangi; katika muundo huchukua vidokezo vya `basis` na `grow` ambavyo mtoto yeyote huchukua (`grow` ni 1 isipokuwa ikisema vinginevyo).

`Spacer` imeandikwa kwa Python peke yake: darasa dogo la kawaida la `Widget` lenye `render`, bila nusu ya markup. Ndiyo mfano mdogo zaidi wa kijenzi ambacho ni Python tu.

## Tazama pia

- [`Spacer` katika marejeo ya maktaba](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Vijenzi](../08-components.md)
