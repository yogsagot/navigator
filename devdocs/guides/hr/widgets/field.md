<!-- source: 42c4982f6bf9 -->
# Field

Natpis i redak koji imenuje, jedan pokraj drugoga, s neobaveznim gumbom `▐↓▌` koji otvara prethodno upisane retke: [Label](label.md), [InputLine](input-line.md) i gumb [History](history-list.md) u jednom retku. Način na koji većina dijaloških okvira traži jedan redak teksta.

![Dva polja u dijaloškom okviru, prvo s gumbom povijesti](../../en/widgets/shots/field.svg)

## U označavanju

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

Polje je visoko jedan redak; ne pišite `height: 1`. Retke upisane u polja istog `history_id` nude sva ta polja; OK bilježi redak, Cancel ne.

## U Pythonu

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

`value` u oba smjera dopire do retka unutra (`field.entry.value`); čitajte ga iz `accept()`.

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `value` | `""` | Tekst u retku (alias od `entry.value`). |
| `label_text` | `""` | Natpis, s jednim nizom `~A~`. |
| `label_width` | `12` | Stupci koje natpis zauzima prije nego što redak počne. |
| `history_id` | `""` | Povijest u koju redak pamti; kad je imenovana, prikazuje se gumb `▐↓▌`, koji zauzima tri stupca. |
| `choices` | `[]` | Stalan popis koji gumb otvara umjesto povijesti. |
| `key` | `""` | Što polje uređuje, po imenu, za stranicu koja svojim poljima zadaje početne vrijednosti i skuplja ih. |

Njegovi dijelovi imaju id-ove: `caption` (`Label`), `entry` (`InputLine`) i `history` (gumb).

## Tipke

| Tipka | Što radi |
|---|---|
| Alt+slovo | Stavlja tipkovnicu u redak; slovo je ono koje natpis označava |
| Down | Otvara povijest ili izbore |

Sve ostale tipke pripadaju widgetu [InputLine](input-line.md).

## Vidi također

- [`Field` u referentnom priručniku knjižnice](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Dijaloški okviri i kontrole](../09-dialogs-and-controls.md)
