<!-- source: 42c4982f6bf9 -->
# Field

Podpis i wiersz, który on nazywa, obok siebie, z opcjonalnym przyciskiem `▐↓▌`, który rozwija wcześniej wpisane
wiersze: [Label](label.md), [InputLine](input-line.md) i przycisk [History](history-list.md) w jednym rzędzie. Tak
większość okien dialogowych prosi o jeden wiersz tekstu.

![Dwa pola w oknie dialogowym, pierwsze z przyciskiem historii](../../en/widgets/shots/field.svg)

## W znacznikach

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

Pole ma jeden wiersz wysokości; nie należy pisać `height: 1`. Wiersze wpisane w pola o tym samym `history_id` są
podpowiadane przez wszystkie z nich; OK zapisuje wiersz, Cancel nie.

## W Pythonie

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

`value` sięga do wiersza wewnątrz (`field.entry.value`) w obie strony; odczytuje się je w `accept()`.

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `value` | `""` | Tekst w wierszu (alias `entry.value`). |
| `label_text` | `""` | Podpis z jednym fragmentem `~A~`. |
| `label_width` | `12` | Kolumny, które zajmuje podpis, zanim zacznie się wiersz. |
| `history_id` | `""` | Historia, do której wiersz zapamiętuje; nazwanie jej pokazuje przycisk `▐↓▌`, który zajmuje trzy kolumny. |
| `choices` | `[]` | Stała lista, którą przycisk rozwija zamiast historii. |
| `key` | `""` | Co pole edytuje, po nazwie, dla strony, która wypełnia i zbiera swoje pola. |

Jego części mają identyfikatory: `caption` (`Label`), `entry` (`InputLine`) i `history` (przycisk).

## Klawisze

| Klawisz | Co robi |
|---|---|
| Alt+litera | Przenosi klawiaturę do wiersza; litera to ta, którą wyróżnia podpis |
| Down | Rozwija historię lub listę wyborów |

Każdy inny klawisz należy do [InputLine](input-line.md).

## Zobacz też

- [`Field` w dokumentacji biblioteki](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Okna dialogowe i kontrolki](../09-dialogs-and-controls.md)
