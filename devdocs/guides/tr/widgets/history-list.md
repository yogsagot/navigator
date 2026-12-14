<!-- source: 712ab3f62a2c -->
# HistoryList

Daha önce yazılan satırların listesi; yanındaki `▐↓▌` düğmesiyle bir giriş satırının üzerine açılır: Turbo Vision'ın
`THistory` ve `THistoryWindow`'u. Düğmeyi, bir `History`'yi, siz yerleştirirsiniz; liste, bir `HistoryList`, onun
açtığı şeydir. Aynı `history_id` değerini adlandıran her düğme, oturumlar arasında veritabanında saklanan tek bir
listeyi paylaşır.

![Geçmişi satırın üzerine açılmış, imleç ikinci girdide olan bir "Find" iletişim kutusu](../../en/widgets/shots/history-list.svg)

## İşaretleme dilinde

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

Düğme satırının hemen ardından gelir ve satırı `link` ile adlandırır. Bir [Field](field.md), bir başlık, bir satır ve
bu düğmenin bir aradaki halidir: bir alanda `history_id: "find"` yazmak yeterlidir.

## Python'da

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

`HISTORY`, her düğmenin kullandığı depodur: `add(id, text)` bir satırı en üste koyar (bir liste en yenisi başta
olmak üzere yirmi satır tutar), `entries(id)` birini geri okur, `remove` ve `clear` unutturur. Resimdeki liste,
satırdaki Down tuşunun yaptığı gibi `History.open()` ile açıldı. Önce satırın kendi `on_key` değerini kaydetti; bu
yüzden liste ikinci girdide, ondan öncekinde açılır.

Yazılanı hatırlamak için başka bir şey yapmak gerekmez: iletişim kutusunu kabul etmek geçmişi olan her satırı
kaydeder, iptal etmek hiçbir şey kaydetmez. Bunu kendiniz yapmak için `button.record()` çağırın.

### Bunun yerine sabit bir liste

`choices` verilen bir düğme geçmiş yerine bunları açar: programın verdiği bir liste, örneğin bir dosyanın
verilebileceği kullanıcılar. Hiçbir şey kaydetmez, satırın zaten tuttuğu girdide açılır ve yazmak listede arama
yapar.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Özellikler

`History`, düğme:

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `link` | `None` | Metnini hatırladığı ve değiştirdiği [InputLine](input-line.md). |
| `history_id` | `""` | Hangi liste; aynı id'yi adlandıran her düğme onu paylaşır. |
| `choices` | `[]` | Boş değilse, geçmiş yerine açılacak sabit bir liste. |

`store`, okuduğu `HistoryStore`'dur; bir program başkasını vermedikçe `HISTORY`. Açtığı `HistoryList`, her yanda
satırdan bir sütun daha geniş ve sekiz satır yüksekliğinde, iletişim kutusuna kırpılmış bir
[ListViewer](list-viewer.md)'dır.

## Olaylar ve tuşlar

| Tuş | Ne yapar |
|---|---|
| Satırda Down ya da `▐↓▌` üzerine tıklama | Satırı kaydeder ve listeyi açar |
| Enter, çift tıklama | Girdiyi satıra, tamamı seçili olarak koyar; böylece yazmak onu değiştirir |
| Esc | Listeyi kapatır; satır olduğu gibi kalır |
| Del | İmlecin altındaki girdiyi unutur (yalnızca geçmişte) |
| Yazmak | Bir `choices` listesinde arar: böyle başlayan ilk girdi |

## Ayrıca bakınız

- [`History` ve `HistoryList`, kütüphane başvurusunda](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Veritabanı](../12-database.md)
