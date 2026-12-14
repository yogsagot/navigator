<!-- source: 312ba75240ee -->
# Cluster

[Seçim qutuları](check-boxes.md) sütunu ilə [radio düymələri](radio-buttons.md) sütununun ortaq cəhəti, Turbo Vision-un `TCluster`-i: öz bəndlərini özü çəkən [Control](control.md); hər bənd qarşısında işarə olan başlıqdır, element onların arasında oxlarla gəzir və hər bəndin hərfinə cavab verir. Öz qaydası olan seçim üçün ondan alt sinif yaradın; bəndin işarəsinin nə göstərdiyi və Space-in ona nə etdiyi alt sinfin bütün fərqidir.

![Beş əlavədən ikisinin seçilə bildiyi dialoq; ikisi seçiləndə qalanları boz olur](../../en/widgets/shots/cluster.svg)

## Nişanlamada

Python-da yazılmış alt sinif nişanlamada kitabxananın klasterləri kimi yerləşdirilir, `items` da onlarınkı kimi tərcümə olunur:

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

Sinfiniz öz modulunda olanda onun yerinə öz sinfinizi idxal edin (`from myapp.picks import Picks`).

## Python-da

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

Qalanını baza edir: oxlar boz bəndin üstündən keçir, klik və ya hərf onu seçmir, işarələr isə tətbiqin görünüşündən gəlir (`[X]`, `(•)` və ya qutular). Bəndlərindən qısa olan klaster ikinci sütuna keçir.

Tip selektoru bütün iyerarxiya boyunca sinif adına görə uyğunlaşır, ona görə `Cluster::item:disabled` seçə bilmədiyi bəndləri artıq boz edir; onların rəngləri sinfin özünün verəcəyi rənglərdir, burada dialoqun klaster rəngləri:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Əvəzində `CheckBoxes`-dan alt sinif yaratsanız, onun görünüşünü də miras alırsınız.

## Alt sinfin nəyi yenidən təyin etdiyi

| Metod | Bazanın cavabı | Nəyi həll edir |
|---|---|---|
| `chosen(index)` | `False` | Bəndin açıq olub-olmadığı. |
| `toggle(index)` | heç nə | Space-in, klikin və ya bəndin hərfinin nə etdiyi. |
| `mark_index(index)` | seçilibsə `1`, əks halda `0` | Beş işarədən hansını göstərdiyi: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | `::mark` hissəsinin üslubunu təyin edən hallar. |
| `item_enabled(index)` | onun `enable_mask` biti | Seçilə bilib-bilmədiyi. |

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `items` | `[]` | Başlıqlar, hər biri istəyə görə `~letter~` ilə. |
| `value` | `0` | Seçilən; mənası alt sinfindir (hər bəndə bir bit, bir indeks). |
| `sel` | `0` | Klaviaturanın hansı bənddə olduğu. Onu hərəkət etdirmək seçmək deyil. |
| `enable_mask` | `-1` | Hər bəndə bir bit: sıfırlanmış bit onu boz edir. |
| `tooltips` | `[]` | Hər bəndə bir, `items` ilə ayaqlaşaraq; `""` klasterin `tooltip`-inə qayıdır. |
| `look` (üslub) | `auto` | İşarələr: `auto` tətbiqə uyğunlaşır, ya da adı ilə bir dəst. |

Hissələr: `::item`, `::mark` və `::shortcut`, `:selected` (fokusda olarkən klaviaturanın bəndi) və `:disabled` ilə. Düymələr: Up/Down hərəkət etdirir, Left/Right bir sütun keçirir, Home/End, Space dəyişdirir.

## Həmçinin baxın

- [`Cluster` kitabxana arayışında](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) və [RadioButtons](radio-buttons.md), kitabxananın ikisi
- [Control](control.md), onun bazası
