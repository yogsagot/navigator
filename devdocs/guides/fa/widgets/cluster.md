<!-- source: 312ba75240ee -->
# Cluster

آنچه ستونی از [جعبه‌های انتخاب](check-boxes.md) و ستونی از [دکمه‌های رادیویی](radio-buttons.md) مشترک دارند،
`TCluster` در Turbo Vision: یک [Control](control.md) که گزینه‌هایش را خودش رسم می‌کند، هر کدام عنوانی با یک علامت
در جلویش، با کلیدهای جهت‌نما میان آن‌ها جابه‌جا می‌شود و به حرف هر گزینه پاسخ می‌دهد. برای انتخابی با قاعدهٔ خاص
خودش از آن زیرکلاس بسازید؛ آنچه علامت یک گزینه نشان می‌دهد و آنچه Space با آن می‌کند، تمام تفاوت زیرکلاس است.

![کادر گفتگویی که در آن دو چاشنی از پنج‌تا را می‌توان برگزید؛ با دو انتخاب، بقیه خاکستری شده‌اند](../../en/widgets/shots/cluster.svg)

## در نشانه‌گذاری

زیرکلاسی که در Python نوشته شده، مانند خوشه‌های کتابخانه در نشانه‌گذاری قرار می‌گیرد و `items` آن همان‌گونه ترجمه
می‌شود که مال آن‌ها:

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

وقتی کلاس خودتان در ماژولی جداگانه قرار گرفت، آن را به جای این یکی import کنید (`from myapp.picks import Picks`).

## در Python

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

بقیهٔ کار را کلاس پایه انجام می‌دهد: کلیدهای جهت‌نما از روی گزینهٔ خاکستری می‌گذرند، کلیک یا حرف آن را انتخاب
نمی‌کند، و علامت‌ها از ظاهر برنامه می‌آیند (`[X]`، `(•)` یا جعبه‌ها). خوشه‌ای که از گزینه‌هایش کوتاه‌تر باشد در
ستون دوم ادامه می‌یابد.

گزینشگر نوع بر اساس نام کلاس در کل سلسله‌مراتب تطبیق می‌دهد، پس `Cluster::item:disabled` همین حالا گزینه‌هایی را
که نمی‌تواند انتخاب کند خاکستری می‌کند؛ رنگ‌هایش را خودش باید بدهد، این‌جا با رنگ‌های خوشه در کادر گفتگو:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

اگر به جای آن از `CheckBoxes` زیرکلاس بسازید، ظاهرش را هم به ارث می‌برید.

## آنچه یک زیرکلاس بازنویسی می‌کند

| متد | پاسخ کلاس پایه | چه چیزی را تعیین می‌کند |
|---|---|---|
| `chosen(index)` | `False` | آیا گزینه روشن است. |
| `toggle(index)` | هیچ | آنچه Space، یک کلیک یا حرف گزینه انجام می‌دهد. |
| `mark_index(index)` | `1` اگر انتخاب شده باشد، وگرنه `0` | کدام‌یک از پنج علامت را نشان می‌دهد: `[ ]`، `[X]`، `[?]`، `( )`، `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | حالت‌هایی که بخش `::mark` بر اساس آن‌ها سبک می‌گیرد. |
| `item_enabled(index)` | بیت آن در `enable_mask` | آیا می‌توان آن را انتخاب کرد. |

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `items` | `[]` | عنوان‌ها، هر یک با یک `~letter~` اختیاری. |
| `value` | `0` | آنچه انتخاب شده؛ معنایش را زیرکلاس تعیین می‌کند (یک بیت برای هر گزینه، یک اندیس). |
| `sel` | `0` | گزینه‌ای که صفحه‌کلید روی آن است. جابه‌جا کردنش انتخاب کردن نیست. |
| `enable_mask` | `-1` | یک بیت برای هر گزینه: بیت صفر آن را خاکستری می‌کند. |
| `tooltips` | `[]` | یکی برای هر گزینه، هم‌گام با `items`؛ `""` به `tooltip` خود خوشه برمی‌گردد. |
| `look` (سبک) | `auto` | علامت‌ها: `auto` از برنامه پیروی می‌کند، یا مجموعه‌ای به نام. |

بخش‌ها: `::item`، `::mark` و `::shortcut`، با `:selected` (گزینهٔ صفحه‌کلید هنگامی که فوکوس دارد) و `:disabled`.
کلیدها: Up/Down جابه‌جا می‌کنند، Left/Right یک ستون جابه‌جا می‌کنند، Home/End، و Space تغییر وضعیت می‌دهد.

## همچنین ببینید

- [`Cluster` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) و [RadioButtons](radio-buttons.md)، دو خوشهٔ کتابخانه
- [Control](control.md)، کلاس پایهٔ آن
