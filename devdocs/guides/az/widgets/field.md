<!-- source: 42c4982f6bf9 -->
# Field

Başlıq və onun adlandırdığı sətir yan-yana, əvvəllər yazılmış sətirləri açan istəyə bağlı `▐↓▌` düyməsi ilə: bir
sırada [Label](label.md), [InputLine](input-line.md) və [History](history-list.md) düyməsi. Dialoqların çoxu bir
sətir mətni məhz belə soruşur.

![Dialoqda iki sahə, birincisi tarixçə düyməsi ilə](../../en/widgets/shots/field.svg)

## Nişanlamada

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

Sahə bir sıra hündürlüyündədir; `height: 1` yazmayın. Eyni `history_id`-li sahələrə yazılmış sətirləri onların
hamısı təklif edir; OK sətri yadda saxlayır, Ləğv et isə saxlamır.

## Python-da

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

`value` içərisindəki sətrə (`field.entry.value`) hər iki istiqamətdə çatır; onu `accept()`-dən oxuyun.

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `value` | `""` | Sətirdəki mətn (`entry.value`-nun ləqəbi). |
| `label_text` | `""` | Bir `~A~` hissəsi olan başlıq. |
| `label_width` | `12` | Sətir başlamazdan əvvəl başlığın tutduğu sütunlar. |
| `history_id` | `""` | Sətrin yadda saxladığı tarixçə; onu adlandırmaq üç sütun tutan `▐↓▌` düyməsini göstərir. |
| `choices` | `[]` | Düymənin tarixçə əvəzinə açdığı sabit siyahı. |
| `key` | `""` | Sahələrini dolduran və toplayan səhifə üçün sahənin adla nəyi redaktə etdiyi. |

Onun hissələrinin id-ləri var: `caption` (`Label`), `entry` (`InputLine`) və `history` (düymə).

## Düymələr

| Düymə | Nə edir |
|---|---|
| Alt+hərf | Klaviaturanı sətrə keçirir; hərf başlığın işarələdiyi hərfdir |
| Down | Tarixçəni və ya seçimləri açır |

Qalan bütün düymələr [InputLine](input-line.md)-ındır.

## Həmçinin baxın

- [`Field` kitabxana arayışında](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Dialoqlar və idarəetmə elementləri](../09-dialogs-and-controls.md)
