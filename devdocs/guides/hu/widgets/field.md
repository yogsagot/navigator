<!-- source: 42c4982f6bf9 -->
# Field

Egy felirat és az általa megnevezett sor egymás mellett, egy elhagyható `▐↓▌` gombbal, amely legördíti a korábban
begépelt sorokat: egy [Label](label.md), egy [InputLine](input-line.md) és egy [History](history-list.md) gomb egy
sorban. A legtöbb párbeszédablak így kér egy sor szöveget.

![Két mező egy párbeszédablakban, az első előzménygombbal](../../en/widgets/shots/field.svg)

## A jelölőnyelvben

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

Egy mező egy sor magas; ne írja ki a `height: 1` sort. Az azonos `history_id`-jű mezőkbe gépelt sorokat mindegyikük
felkínálja; az OK rögzíti a sort, a Mégse nem.

## Pythonban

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

A `value` mindkét irányban a benne lévő sort éri el (`field.entry.value`); az `accept()`-ben olvassa ki.

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `value` | `""` | A sor szövege (az `entry.value` álneve). |
| `label_text` | `""` | A felirat, egy `~A~` szakasszal. |
| `label_width` | `12` | Az oszlopok, amelyeket a felirat a sor kezdete előtt elfoglal. |
| `history_id` | `""` | Az előzmény, amelybe a sor megjegyzi a szöveget; ha megad egyet, megjelenik a `▐↓▌` gomb, amely három oszlopot foglal. |
| `choices` | `[]` | Egy rögzített lista, amelyet a gomb előzmény helyett legördít. |
| `key` | `""` | Amit a mező szerkeszt, név szerint, egy olyan oldal számára, amely kezdőértéket ad a mezőinek és összegyűjti őket. |

Részeinek azonosítója van: `caption` (a `Label`), `entry` (az `InputLine`) és `history` (a gomb).

## Billentyűk

| Billentyű | Mit csinál |
|---|---|
| Alt+betű | A billentyűzetet a sorba viszi; a betű az, amelyet a felirat jelöl |
| Down | Legördíti az előzményeket vagy a választásokat |

Minden más billentyű az [InputLine](input-line.md)-é.

## Lásd még

- [`Field` a könyvtári referenciában](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Párbeszédablakok és vezérlőelemek](../09-dialogs-and-controls.md)
