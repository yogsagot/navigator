<!-- source: 42c4982f6bf9 -->
# Field

Bir başlık ve adlandırdığı satır, yan yana, daha önce yazılan satırları açan isteğe bağlı bir `▐↓▌` düğmesiyle: bir
satırda bir [Label](label.md), bir [InputLine](input-line.md) ve bir [History](history-list.md) düğmesi. Çoğu
iletişim kutusunun bir satır metin isteme yolu.

![Bir iletişim kutusunda iki alan, ilki geçmiş düğmeli](../../en/widgets/shots/field.svg)

## İşaretleme dilinde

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

Bir alan bir satır yüksekliğindedir; `height: 1` yazmayın. Aynı `history_id` değerine sahip alanlara yazılan
satırlar hepsi tarafından önerilir; OK satırı kaydeder, Cancel kaydetmez.

## Python'da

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

`value`, içerideki satıra (`field.entry.value`) her iki yönde de ulaşır; onu `accept()` içinden okuyun.

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `value` | `""` | Satırdaki metin (`entry.value` değerinin takma adı). |
| `label_text` | `""` | Bir `~A~` parçası içeren başlık. |
| `label_width` | `12` | Satır başlamadan önce başlığın kapladığı sütunlar. |
| `history_id` | `""` | Satırın içine hatırladığı geçmiş; bir tane adlandırmak, üç sütun kaplayan `▐↓▌` düğmesini gösterir. |
| `choices` | `[]` | Düğmenin geçmiş yerine açtığı sabit bir liste. |
| `key` | `""` | Alanlarını dolduran ve toplayan bir sayfa için, alanın adıyla neyi düzenlediği. |

Parçalarının id'leri vardır: `caption` (`Label`), `entry` (`InputLine`) ve `history` (düğme).

## Tuşlar

| Tuş | Ne yapar |
|---|---|
| Alt+harf | Klavyeyi satıra koyar; harf, başlığın işaretlediği harftir |
| Down | Geçmişi ya da seçenekleri açar |

Diğer her tuş [InputLine](input-line.md)'ınkidir.

## Ayrıca bakınız

- [`Field`, kütüphane başvurusunda](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [İletişim kutuları ve denetim öğeleri](../09-dialogs-and-controls.md)
