<!-- source: ff1567019586 -->
# ChoiceLine

Isang linyang pinipilian, hindi tinatipahan: ang teksto nito ay maaari lamang manggaling sa isang nakapirming listahan,
na ibinababa ng button na `▐↓▌` sa tabi nito. Mukha itong [InputLine](input-line.md) at tumatanggap ng focus gaya nito,
kaya hindi maaaring magkaroon ng maling tipa. Ginagamit ito ng karamihan sa mga dialog box sa pamamagitan ng
[ChoiceField](choice-field.md), na nagdaragdag ng caption at ng button.

![Isang choice line na may lamang "root", kasama ang button nito para ibaba ang listahan](../../en/widgets/shots/choice-line.svg)

## Sa markup

Ang listahan ay pag-aari ng button, isang `History` na binigyan ng `choices` at naka-link sa linya:

```nml
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Owner"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~O~wner"
        link: owner

    ChoiceLine:
        id: owner
        x: 11
        y: 2
        width: 24

    History:
        x: 35
        y: 2
        width: 3
        height: 1
        link: owner
        choices: ["root", "daemon", "www-data", "nobody"]
```

## Sa Python

<!-- shot: 46x10 -->
```python
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=8)
    owner = ChoiceLine(parent=dialog, x=11, y=2, width=24, value="root")
    History(parent=dialog, x=35, y=2, width=3, height=1, link=owner,
            choices=["root", "daemon", "www-data", "nobody"])
    Label(parent=dialog, x=2, y=2, width=8, text="~O~wner", link=owner)
    return dialog
```

Ibinababa ng `owner.drop()` ang listahan mula sa code; ang `owner.value` ang napili.

## Mga property

Walang idinadagdag na property ang `ChoiceLine` sa mga property ng [InputLine](input-line.md): ang `value` ang teksto,
isa sa mga `choices` ng button o ang itinakda rito sa simula. Ang listahan ay ang `choices` ng naka-link na `History`.

## Mga key

| Key | Ginagawa nito |
|---|---|
| Anumang key maliban sa mga nasa ibaba, kasama ang Enter | Ibaba ang listahan; sinisimulan din ng isang printable na key ang paghahanap nito, kaya ang `ro` ay napupunta sa `root` |
| Tab, Shift+Tab, Esc, Alt+titik | Iniiwan sa dialog box |
| Up, Down | Iniiwan sa dialog box |

Ibinababa rin ng pag-click ang listahan; tinatanggihan ang paste. Sa nakababang listahan, kinukuha ng Enter o ng
pag-double-click ang entry, at iniiwan ng Esc ang linya gaya ng dati.

## Tingnan din

- [`ChoiceLine` sa sanggunian ng library](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Mga dialog at control](../09-dialogs-and-controls.md)
