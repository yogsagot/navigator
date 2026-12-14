<!-- source: 42c4982f6bf9 -->
# Field

Caption at ang linyang pinangangalanan nito, magkatabi, may opsyonal na button na `▐↓▌` na nagbababa ng mga linyang
na-type dati: isang [Label](label.md), isang [InputLine](input-line.md) at isang button ng
[History](history-list.md) sa iisang hilera. Ito ang paraan ng karamihan ng dialog box para humingi ng isang linya ng
teksto.

![Dalawang field sa isang dialog box, ang una ay may button ng kasaysayan](../../en/widgets/shots/field.svg)

## Sa markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Connect to a server.
ConnectDialog(Dialog):
    modal_width: 50
    modal_height: 11
    title: "Connect"

    Field:
        id: host
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~H~ost"
        label_width: 8
        history_id: "connect_host"

    Field:
        id: user
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~U~ser"
        label_width: 8
```

Isang hilera ang taas ng field; huwag isulat ang `height: 1`. Iniaalok ng lahat ng field na may iisang `history_id`
ang mga linyang na-type sa alinman sa kanila; itinatala ng OK ang linya, hindi ng Cancel.

## Sa Python

<!-- shot: 56x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=50, modal_height=11)
    host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8,
                 history_id="connect_host")
    host.value = "example.org"
    user = Field(parent=dialog, x=2, y=4, width=46, label_text="~U~ser", label_width=8)
    user.choices = ["root", "juris"]          # a fixed list instead of a history
    return dialog
```

Naaabot ng `value` ang linya sa loob (`field.entry.value`) sa parehong direksyon; basahin ito mula sa `accept()`.

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `value` | `""` | Ang teksto sa linya (alias ng `entry.value`). |
| `label_text` | `""` | Ang caption, may isang `~A~` na bahagi. |
| `label_width` | `12` | Ang mga column na kinukuha ng caption bago magsimula ang linya. |
| `history_id` | `""` | Ang kasaysayang pinagtatandaan ng linya; ipinapakita ng pagpapangalan ng isa ang button na `▐↓▌`, na kumukuha ng tatlong column. |
| `choices` | `[]` | Nakapirming listahan na ibinababa ng button sa halip na kasaysayan. |
| `key` | `""` | Ang ine-edit ng field, ayon sa pangalan, para sa pahinang nagbibigay ng panimulang value at kumukolekta ng mga field nito. |

May mga id ang mga bahagi nito: `caption` (ang `Label`), `entry` (ang `InputLine`) at `history` (ang button).

## Mga key

| Key | Ginagawa nito |
|---|---|
| Alt+titik | Inilalagay ang keyboard sa linya, ang titik ay ang minamarkahan ng caption |
| Down | Ibinababa ang kasaysayan o ang mga pagpipilian |

Sa [InputLine](input-line.md) ang bawat iba pang key.

## Tingnan din

- [`Field` sa sanggunian ng library](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Mga dialog at control](../09-dialogs-and-controls.md)
