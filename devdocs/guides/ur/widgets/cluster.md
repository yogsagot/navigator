<!-- source: 312ba75240ee -->
# Cluster

[چیک باکسز](check-boxes.md) کے ایک کالم اور [ریڈیو بٹنوں](radio-buttons.md) کے ایک کالم میں جو مشترک ہے، Turbo Vision کا `TCluster`: ایک [Control](control.md) جو اپنے آئٹمز خود ڈرا کرتا ہے، ہر آئٹم ایک کیپشن جس کے آگے ایک نشان ہو، تیر والی کلیدوں سے ان میں حرکت کرتا ہے اور ہر آئٹم کے حرف کا جواب دیتا ہے۔ اپنے الگ اصول والے انتخاب کے لیے اس کی سب کلاس بنائیں؛ آئٹم کا نشان کیا دکھاتا ہے اور Space اس کے ساتھ کیا کرتی ہے، سب کلاس کا سارا فرق یہی ہے۔

![ایک ڈائیلاگ باکس جس میں پانچ میں سے دو ٹاپنگز چنی جا سکتی ہیں؛ دو چن لینے پر باقی مدھم ہو جاتی ہیں](../../en/widgets/shots/cluster.svg)

## مارک اپ میں

Python میں لکھی گئی سب کلاس مارک اپ میں لائبریری کے clusters کی طرح رکھی جاتی ہے، اور `items` کا ترجمہ ویسے ہی ہوتا ہے جیسے ان کا:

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

جب آپ کی اپنی کلاس اپنے الگ ماڈیول میں ہو تو اس کی جگہ اسے امپورٹ کریں (`from myapp.picks import Picks`)۔

## Python میں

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

باقی کام بیس کلاس کرتی ہے: تیر والی کلیدیں مدھم آئٹم کو پھلانگ جاتی ہیں، کلک یا حرف اسے نہیں چنتا، اور نشان ایپلیکیشن کی شکل سے آتے ہیں (`[X]`، `(•)`، یا باکس)۔ جو cluster اپنے آئٹمز سے چھوٹا ہو وہ دوسرے کالم میں جاری رہتا ہے۔

ٹائپ سلیکٹر پوری کلاس درجہ بندی پر کلاس کے نام سے میل کھاتا ہے، اس لیے `Cluster::item:disabled` پہلے ہی ان آئٹمز کو مدھم کر دیتا ہے جنہیں یہ نہیں لے سکتا؛ اس کے رنگ دینا اس کا اپنا کام ہے، یہاں ڈائیلاگ باکس کے cluster رنگوں میں:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

اس کے بجائے `CheckBoxes` کی سب کلاس بنائیں تو اس کی شکل بھی ورثے میں مل جاتی ہے۔

## سب کلاس کیا اوور رائیڈ کرتی ہے

| میتھڈ | بیس کلاس کا جواب | یہ کیا طے کرتا ہے |
|---|---|---|
| `chosen(index)` | `False` | آیا آئٹم آن ہے۔ |
| `toggle(index)` | کچھ نہیں | Space، کلک یا آئٹم کا حرف کیا کرتا ہے۔ |
| `mark_index(index)` | چنا ہوا ہو تو `1`، ورنہ `0` | پانچ نشانوں میں سے کون سا دکھاتا ہے: `[ ]`، `[X]`، `[?]`، `( )`، `(•)`۔ |
| `mark_states(index)` | `{"checked": chosen}` | وہ حالتیں جن کے مطابق `::mark` حصے کا اسٹائل بنتا ہے۔ |
| `item_enabled(index)` | اس کا `enable_mask` بٹ | آیا اسے چنا جا سکتا ہے۔ |

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `items` | `[]` | کیپشنز، ہر ایک میں ایک اختیاری `~letter~`۔ |
| `value` | `0` | کیا چنا گیا ہے؛ اس کا مطلب سب کلاس طے کرتی ہے (ہر آئٹم کا ایک بٹ، یا ایک انڈیکس)۔ |
| `sel` | `0` | کی بورڈ کس آئٹم پر ہے۔ اسے ہلانا چننا نہیں ہے۔ |
| `enable_mask` | `-1` | ہر آئٹم کا ایک بٹ: صاف کیا گیا بٹ اسے مدھم کر دیتا ہے۔ |
| `tooltips` | `[]` | ہر آئٹم کے لیے ایک، `items` کے ساتھ ترتیب میں؛ `""` ہو تو cluster کا `tooltip` استعمال ہوتا ہے۔ |
| `look` (style) | `auto` | نشان: `auto` ایپلیکیشن کی پیروی کرتا ہے، یا نام سے کوئی سیٹ۔ |

حصے: `::item`، `::mark` اور `::shortcut`، ساتھ میں `:selected` (فوکس ہونے پر کی بورڈ والا آئٹم) اور `:disabled`۔ کلیدیں: Up/Down حرکت دیتی ہیں، Left/Right ایک کالم حرکت دیتی ہیں، Home/End، اور Space ٹوگل کرتی ہے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `Cluster`](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) اور [RadioButtons](radio-buttons.md)، لائبریری کے دو clusters
- [Control](control.md)، اس کی بیس کلاس
