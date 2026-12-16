<!-- source: 312ba75240ee -->
# Cluster

[Сонгох нүдний](check-boxes.md) багана ба [радио товчны](radio-buttons.md) баганын нийтлэг зүйл, Turbo Vision-ий
`TCluster`: зүйлсээ өөрөө зурдаг [Control](control.md); зүйл бүр нь өмнөө тэмдэгтэй бичвэр бөгөөд сумаар тэдгээрийн
хооронд шилжиж, зүйл бүрийн үсэгт хариулдаг. Өөрийн дүрэмтэй сонголтод түүнээс дэд класс үүсгэ; зүйлийн тэмдэг юуг
харуулах, Space түүнд юу хийх нь л дэд классын бүх ялгаа.

![Таван нэмэлтээс хоёрыг сонгож болох харилцах цонх; хоёрыг сонгосны дараа үлдсэн нь саарал болсон](../../en/widgets/shots/cluster.svg)

## Тэмдэглэгээнд

Python-оор бичсэн дэд класс тэмдэглэгээнд сангийн бусад кластер шиг байрлана, `items` нь тэдгээрийнх шиг орчуулагдана:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Two of five, the cluster on this page's Python half standing in as CheckBoxes.
Toppings(Dialog):
    modal_width: 34
    modal_height: 12
    title: "Pizza"
    buttons: "ok"

    CheckBoxes:
        id: picks
        x: 3
        y: 2
        width: 28
        height: 5
        items: ["~C~heese", "~H~am", "~M~ushrooms", "~O~lives", "~P~ineapple"]
        value: 0b00101
```

Өөрийн классаа тусдаа модульд орсны дараа энэ байранд импортлоорой (`from myapp.picks import Picks`).

## Python-д

<!-- shot: 40x14 -->
```python
from navkit.reactive import reactive
from navml.widgets.dialog.cluster import Cluster
from navml.widgets.dialog.dialog import Dialog


class Picks(Cluster):
    """Check boxes that allow at most `limit` ticks: the rest grey out once that many are."""

    limit: int = reactive(2)

    def chosen(self, index: int) -> bool:
        return bool(self.value >> index & 1)

    def count(self) -> int:
        return bin(self.value).count("1")

    def item_enabled(self, index: int) -> bool:
        return super().item_enabled(index) and (self.chosen(index) or self.count() < self.limit)

    def toggle(self, index: int) -> None:
        self.value ^= 1 << index


def example() -> Dialog:
    dialog = Dialog(title="Pizza", buttons="ok", modal_width=34, modal_height=12)
    Picks(parent=dialog, x=3, y=2, width=28, height=5, limit=2, value=0b00101,
          items=["~C~heese", "~H~am", "~M~ushrooms", "~O~lives", "~P~ineapple"])
    return dialog
```

Үлдсэнийг үндсэн класс хийнэ: сумнууд саарал зүйлийг алгасна, хулганаар дарах эсвэл үсэг түүнийг сонгохгүй, тэмдгүүд
програмын харагдах байдлаас ирнэ (`[X]`, `(•)`, эсвэл хайрцагнууд). Зүйлсээсээ намхан кластер хоёр дахь баганад
үргэлжилнэ.

Төрлийн сонгогч (selector) классын нэрээр бүх удамшлын шатлалаар таардаг тул `Cluster::item:disabled` нь сонгож
болохгүй зүйлсийг аль хэдийн саарал болгодог; өнгийг нь өөрөө өгнө, энд харилцах цонхны кластерын өнгөөр:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Оронд нь `CheckBoxes`-оос дэд класс үүсгэвэл түүний харагдах байдлыг ч мөн өвлөнө.

## Дэд класс юуг дахин тодорхойлдог

| Метод | Үндсэн классын хариу | Юуг шийддэг |
|---|---|---|
| `chosen(index)` | `False` | Зүйл асаалттай эсэх. |
| `toggle(index)` | юу ч үгүй | Space, хулганаар дарах эсвэл зүйлийн үсэг юу хийх. |
| `mark_index(index)` | сонгогдсон бол `1`, эс бөгөөс `0` | Таван тэмдгийн алийг харуулах: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | `::mark` хэсгийн загварыг тодорхойлох төлөвүүд. |
| `item_enabled(index)` | түүний `enable_mask` бит | Сонгож болох эсэх. |

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `items` | `[]` | Бичвэрүүд, тус бүр сонголтот `~letter~`-тэй. |
| `value` | `0` | Юу сонгогдсон; утгыг нь дэд класс тодорхойлно (зүйл бүрт нэг бит, эсвэл индекс). |
| `sel` | `0` | Гар аль зүйл дээр байгаа. Түүнийг шилжүүлэх нь сонгох биш. |
| `enable_mask` | `-1` | Зүйл бүрт нэг бит: цэвэрлэсэн бит түүнийг саарал болгоно. |
| `tooltips` | `[]` | Зүйл бүрт нэг, `items`-тэй зэрэгцэн; `""` бол кластерын `tooltip` руу буцна. |
| `look` (загвар) | `auto` | Тэмдгүүд: `auto` програмыг дагана, эсвэл нэрээр нь сонгосон багц. |

Хэсгүүд: `::item`, `::mark` ба `::shortcut`, `:selected` (фокустай үед гарын зүйл) ба `:disabled`-тэй.
Товчнууд: Up/Down шилжинэ, Left/Right багана шилжинэ, Home/End, Space асааж унтраана.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `Cluster`](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) ба [RadioButtons](radio-buttons.md), сангийн хоёр нь
- [Control](control.md), түүний үндсэн класс
