<!-- source: 312ba75240ee -->
# Cluster

ما يشترك فيه عمود من [مربعات الاختيار](check-boxes.md) وعمود من [أزرار الراديو](radio-buttons.md)، أي `TCluster` من Turbo Vision: [Control](control.md) يرسم عناصره بنفسه، كل منها تسمية أمامها علامة، ويتنقل بينها بالأسهم ويستجيب لحرف كل عنصر. اشتق منه صنفا فرعيا لاختيار له قاعدته الخاصة؛ فما تُظهره علامة العنصر وما يفعله Space به هما كل ما يميّز الصنف الفرعي.

![مربع حوار يمكن فيه اختيار إضافتين من خمس؛ بعد اختيار اثنتين تُعتَّم البقية](../../en/widgets/shots/cluster.svg)

## في الترميز

الصنف الفرعي المكتوب في Python يوضع في الترميز كما توضع مجموعات المكتبة، وتُترجم `items` الخاصة به كما تُترجم خاصتها:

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

استورد صنفك الخاص في مكانه (`from myapp.picks import Picks`) حين يصير في وحدة خاصة به.

## في Python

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

والصنف الأساسي يتولى الباقي: تتخطى الأسهم العنصر المعتَّم، ولا تأخذه نقرة ولا حرف، والعلامات تأتي من مظهر التطبيق (`[X]` أو `(•)` أو مربعات). المجموعة الأقصر من عناصرها تمتد إلى عمود ثانٍ.

محدِّد النوع يطابق باسم الصنف عبر التسلسل الهرمي كله، فـ `Cluster::item:disabled` يعتّم مسبقا العناصر التي لا يمكنها أخذها؛ أما ألوانها فهي لها أن تعطيها، وهنا بألوان مجموعات مربع الحوار:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

اشتق من `CheckBoxes` بدلا منه فترث مظهره أيضا.

## ما يعيد الصنف الفرعي تعريفه

| التابع | إجابة الصنف الأساسي | ما يقرره |
|---|---|---|
| `chosen(index)` | `False` | هل العنصر مفعّل. |
| `toggle(index)` | لا شيء | ما يفعله Space أو النقرة أو حرف العنصر. |
| `mark_index(index)` | `1` إن كان مختارا، وإلا `0` | أي العلامات الخمس يُظهر: `[ ]`، `[X]`، `[?]`، `( )`، `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | الحالات التي يُنسَّق بها الجزء `::mark`. |
| `item_enabled(index)` | بته في `enable_mask` | هل يمكن اختياره. |

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `items` | `[]` | التسميات، لكل منها `~letter~` اختياري. |
| `value` | `0` | ما اختير؛ معناه للصنف الفرعي (بت لكل عنصر، أو فهرس). |
| `sel` | `0` | العنصر الذي عليه لوحة المفاتيح. تحريكه ليس اختيارا. |
| `enable_mask` | `-1` | بت لكل عنصر: البت المصفَّر يعتّمه. |
| `tooltips` | `[]` | واحد لكل عنصر، بالتوازي مع `items`؛ `""` يرجع إلى `tooltip` المجموعة. |
| `look` (نمط) | `auto` | العلامات: `auto` يتبع التطبيق، أو مجموعة بالاسم. |

الأجزاء: `::item` و`::mark` و`::shortcut`، مع `:selected` (عنصر لوحة المفاتيح حين يكون عليه التركيز) و`:disabled`. المفاتيح: Up/Down للتنقل، Left/Right للتنقل عمودا، Home/End، وSpace يبدّل.

## انظر أيضا

- [`Cluster` في مرجع المكتبة](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) و[RadioButtons](radio-buttons.md)، مجموعتا المكتبة
- [Control](control.md)، صنفه الأساسي
