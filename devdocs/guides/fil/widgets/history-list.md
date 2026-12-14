<!-- source: 712ab3f62a2c -->
# HistoryList

Ang listahan ng mga linyang na-type dati, ibinababa sa ibabaw ng input line ng button na `▐↓▌` sa tabi nito: ang
`THistory` at `THistoryWindow` ng Turbo Vision. Ikaw ang naglalagay ng button, isang `History`; ang listahan, isang
`HistoryList`, ang binubuksan nito. Iisang listahan ang pinagsasaluhan ng bawat button na nagpapangalan ng parehong
`history_id`, at itinatago ito sa database sa pagitan ng mga session.

![Dialog box na "Find" na nakababa ang kasaysayan nito sa ibabaw ng linya, nasa ikalawang entry ang cursor](../../en/widgets/shots/history-list.svg)

## Sa markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask what to look for, offering what was looked for before.
FindDialog(Dialog):
    modal_width: 44
    modal_height: 12
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~T~ext to find"
        link: text

    InputLine:
        id: text
        x: 3
        y: 3
        anchors:
            right: 6

    History:
        link: text
        history_id: "find"
        y: 3
        width: 3
        anchors:
            right: 3
```

Kasunod mismo ng linya nito ang button at pinangangalanan nito ang linya sa pamamagitan ng `link`. Ang
[Field](field.md) ay caption, linya at ang button na ito sa iisa: `history_id: "find"` lang sa isang field ang
kailangan.

## Sa Python

<!-- shot: 48x14 -->
```python
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    for earlier in ("TODO", "def render", "class Widget", "import asyncio"):
        HISTORY.add("find", earlier)          # newest first: "import asyncio" on top
    dialog = Dialog(title="Find", modal_width=44, modal_height=12)
    text = InputLine(parent=dialog, x=3, y=3, width=35, value="on_key")
    Label(parent=dialog, x=2, y=2, width=20, text="~T~ext to find", link=text)
    History(parent=dialog, x=38, y=3, width=3, link=text, history_id="find")
    return dialog
```

Ang `HISTORY` ang imbakang ginagamit ng bawat button: naglalagay ang `add(id, text)` ng linya sa itaas (dalawampu ang
itinatago ng isang listahan, pinakabago ang una), binabasa pabalik ng `entries(id)` ang isa, at nakakalimot ang
`remove` at `clear`. Ibinaba ang listahan sa larawan ng `History.open()`, gaya ng ginagawa ng Down sa linya. Itinala
muna nito ang sariling `on_key` ng linya, kaya bumubukas ang listahan sa ikalawang entry, ang nauna.

Wala nang kailangang gawin para matandaan ang na-type: itinatala ng pagtanggap sa dialog box ang bawat linyang may
kasaysayan, at walang itinatala ang pagkansela nito. Tawagin ang `button.record()` para ikaw mismo ang gumawa nito.

### Nakapirming listahan sa halip

Ibinababa ng button na binigyan ng `choices` ang mga iyon sa halip na kasaysayan: listahang iniaabot ng programa,
gaya ng mga user na maaaring pagbigyan ng isang file. Wala itong itinatala, bumubukas ito sa entry na hawak na ng
linya, at hinahanap ito ng pagta-type.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Mga property

`History`, ang button:

| Property | Default | Ano ito |
|---|---|---|
| `link` | `None` | Ang [InputLine](input-line.md) na tinatandaan at pinapalitan nito ang teksto. |
| `history_id` | `""` | Kung aling listahan; pinagsasaluhan ito ng bawat button na nagpapangalan ng parehong id. |
| `choices` | `[]` | Nakapirming listahang ibababa sa halip na kasaysayan, kapag hindi walang laman. |

Ang `store` ay ang `HistoryStore` na binabasa nito, `HISTORY` maliban kung iba ang iniabot ng programa. Ang
`HistoryList` na ibinababa nito ay isang [ListViewer](list-viewer.md) na mas malapad nang isang column kaysa sa linya
sa bawat panig at walong hilera ang taas, pinuputol sa loob ng dialog box.

## Mga event at key

| Key | Ginagawa nito |
|---|---|
| Down sa linya, o click sa `▐↓▌` | Itinatala ang linya at ibinababa ang listahan |
| Enter, pag-double-click | Inilalagay ang entry sa linya, piling buo, kaya pinapalitan ito ng pagta-type |
| Esc | Isinasara ang listahan; nananatili ang linya gaya ng dati |
| Del | Kinakalimutan ang entry sa ilalim ng cursor (kasaysayan lamang) |
| Pagta-type | Hinahanap sa listahang `choices`: ang unang entry na ganoon ang simula |

## Tingnan din

- [`History` at `HistoryList` sa sanggunian ng library](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Ang database](../12-database.md)
