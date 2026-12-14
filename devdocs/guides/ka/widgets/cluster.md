<!-- source: 312ba75240ee -->
# Cluster

ის, რაც საერთო აქვს [ალმების](check-boxes.md) სვეტსა და [გადამრთველების](radio-buttons.md) სვეტს, Turbo Vision-ის `TCluster`: [Control](control.md), რომელიც თავის პუნქტებს თავად ხატავს — თითოეული წარწერაა, წინ ნიშნით, — ისრებით მათ შორის მოძრაობს და ყოველი პუნქტის ასოს პასუხობს. შექმენით მისი ქვეკლასი არჩევანისთვის, რომელსაც საკუთარი წესი აქვს; რას აჩვენებს პუნქტის ნიშანი და რას უკეთებს მას Space — მხოლოდ ამით განსხვავდება ქვეკლასი.

![დიალოგური ფანჯარა, სადაც ხუთი ინგრედიენტიდან ორის არჩევა შეიძლება; ორის არჩევის შემდეგ დანარჩენები ნაცრისფერია](../../en/widgets/shots/cluster.svg)

## მარკირებაში

Python-ში დაწერილი ქვეკლასი მარკირებაში ისევე თავსდება, როგორც ბიბლიოთეკის კლასტერები, და მისი `items` ისევე ითარგმნება, როგორც მათი:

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

როცა თქვენი კლასი საკუთარ მოდულში იქნება, მის ადგილას ის შემოიტანეთ (`from myapp.picks import Picks`).

## Python-ში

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

დანარჩენს საბაზო კლასი აკეთებს: ისრები ნაცრისფერ პუნქტს გამოტოვებს, დაწკაპუნება ან ასო მას ვერ ირჩევს, ნიშნები კი აპლიკაციის იერსახიდან მოდის (`[X]`, `(•)` ან ყუთები). კლასტერი, რომელიც თავის პუნქტებზე დაბალია, მეორე სვეტში გრძელდება.

ტიპის სელექტორი კლასის სახელს მთელ იერარქიაში ემთხვევა, ამიტომ `Cluster::item:disabled` უკვე ნაცრისფრად ხატავს პუნქტებს, რომლებსაც ის ვერ იღებს; ფერები კი მას თავად უნდა მიეცეს, აქ დიალოგის კლასტერის ფერებით:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

თუ ამის ნაცვლად `CheckBoxes`-ის ქვეკლასს შექმნით, მის იერსახესაც მემკვიდრეობით მიიღებთ.

## რას გადაფარავს ქვეკლასი

| მეთოდი | საბაზო კლასის პასუხი | რას წყვეტს |
|---|---|---|
| `chosen(index)` | `False` | ჩართულია თუ არა პუნქტი. |
| `toggle(index)` | არაფერი | რას აკეთებს Space, დაწკაპუნება ან პუნქტის ასო. |
| `mark_index(index)` | `1`, თუ არჩეულია, თორემ `0` | ხუთი ნიშნიდან რომელს აჩვენებს: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | მდგომარეობები, რომლებითაც ნაწილი `::mark` სტილდება. |
| `item_enabled(index)` | მისი ბიტი `enable_mask`-ში | შეიძლება თუ არა მისი არჩევა. |

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `items` | `[]` | წარწერები, თითოეული არასავალდებულო `~letter~`-ით. |
| `value` | `0` | რა არის არჩეული; მისი მნიშვნელობა ქვეკლასზეა დამოკიდებული (ბიტი თითო პუნქტზე, ინდექსი). |
| `sel` | `0` | რომელ პუნქტზეა კლავიატურა. მისი გადაადგილება არჩევა არ არის. |
| `enable_mask` | `-1` | ბიტი თითო პუნქტზე: განულებული ბიტი პუნქტს ნაცრისფრად ხატავს. |
| `tooltips` | `[]` | თითო პუნქტზე ერთი, `items`-თან შესაბამისობაში; `""` კლასტერის `tooltip`-ს უბრუნდება. |
| `look` (სტილი) | `auto` | ნიშნები: `auto` აპლიკაციას მიჰყვება, ან ნაკრები სახელით. |

ნაწილები: `::item`, `::mark` და `::shortcut`, მდგომარეობებით `:selected` (კლავიატურის პუნქტი, როცა ფოკუსშია) და `:disabled`. ღილაკები: Up/Down გადაადგილდება, Left/Right სვეტზე გადადის, Home/End, Space ცვლის მდგომარეობას.

## იხილეთ აგრეთვე

- [`Cluster` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) და [RadioButtons](radio-buttons.md), ბიბლიოთეკის ორი კლასტერი
- [Control](control.md), მისი საბაზო კლასი
