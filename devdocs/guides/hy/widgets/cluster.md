<!-- source: 312ba75240ee -->
# Cluster

Այն, ինչ ընդհանուր ունեն [նշատուփերի](check-boxes.md) սյունակը և [ռադիո կոճակների](radio-buttons.md) սյունակը. Turbo Vision-ի `TCluster` դասը՝ [Control](control.md), որն ինքն է նկարում իր տարրերը, յուրաքանչյուրը՝ մակագրություն՝ դիմացը նշանով, շարժվում է դրանց միջով սլաքներով և արձագանքում յուրաքանչյուր տարրի տառին։ Ստեղծեք դրա ենթադասը սեփական կանոն ունեցող ընտրության համար. ենթադասի ողջ տարբերությունն այն է, թե ինչ է ցույց տալիս տարրի նշանը և ինչ է անում Space-ը նրա հետ։

![Երկխոսության պատուհան, որտեղ պիցցայի հինգ լցոնից կարելի է ընտրել երկուսը. երկուսն ընտրելուց հետո մնացածը մոխրագույն են](../../en/widgets/shots/cluster.svg)

## Նշագրման մեջ

Python-ով գրված ենթադասը նշագրման մեջ տեղադրվում է գրադարանի կլաստերների նման, իսկ նրա `items`-ը թարգմանվում է այնպես, ինչպես նրանցը.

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

Ձեր սեփական դասը ներմուծեք դրա փոխարեն (`from myapp.picks import Picks`), երբ այն իր առանձին մոդուլում լինի։

## Python-ում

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

Մնացածն անում է բազային դասը. սլաքներն անցնում են մոխրագույն տարրի վրայով, սեղմումը կամ տառը այն չի ընտրում, իսկ նշանները գալիս են հավելվածի տեսքից (`[X]`, `(•)` կամ տուփեր)։ Իր տարրերից կարճ կլաստերը շարունակվում է երկրորդ սյունակում։

Տիպի սելեկտորը համընկնում է դասի անունով ամբողջ հիերարխիայում, ուստի `Cluster::item:disabled`-ն արդեն մոխրագույն է դարձնում այն տարրերը, որոնք նա չի կարող ընտրել. նրա գույները տալը իր գործն է, այստեղ՝ երկխոսության պատուհանի կլաստերների գույներով.

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Փոխարենը ստեղծեք `CheckBoxes`-ի ենթադաս, և կժառանգեք նաև նրա տեսքը։

## Ինչ է վերասահմանում ենթադասը

| Մեթոդ | Բազայի պատասխանը | Ինչ է որոշում |
|---|---|---|
| `chosen(index)` | `False` | Արդյոք տարրը միացված է։ |
| `toggle(index)` | ոչինչ | Ինչ են անում Space-ը, սեղմումը կամ տարրի տառը։ |
| `mark_index(index)` | `1`, եթե ընտրված է, այլապես `0` | Հինգ նշաններից որն է այն ցույց տալիս. `[ ]`, `[X]`, `[?]`, `( )`, `(•)`։ |
| `mark_states(index)` | `{"checked": chosen}` | Վիճակները, ըստ որոնց ոճավորվում է `::mark` մասը։ |
| `item_enabled(index)` | իր բիթը `enable_mask`-ում | Արդյոք այն կարելի է ընտրել։ |

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `items` | `[]` | Մակագրությունները, յուրաքանչյուրը՝ ոչ պարտադիր `~letter~`-ով։ |
| `value` | `0` | Այն, ինչ ընտրված է. դրա իմաստը ենթադասինն է (բիթ մեկ տարրի համար, ինդեքս)։ |
| `sel` | `0` | Որ տարրի վրա է ստեղնաշարը։ Այն տեղափոխելը ընտրել չէ։ |
| `enable_mask` | `-1` | Մեկ բիթ մեկ տարրի համար. զրոյացված բիթը տարրը մոխրագույն է դարձնում։ |
| `tooltips` | `[]` | Մեկը մեկ տարրի համար, `items`-ին համաքայլ. `""`-ի դեպքում օգտագործվում է կլաստերի `tooltip`-ը։ |
| `look` (ոճ) | `auto` | Նշանները. `auto`-ն հետևում է հավելվածին, կամ նշվում է հավաքածու՝ անունով։ |

Մասեր՝ `::item`, `::mark` և `::shortcut`, `:selected` (ստեղնաշարի տարրը, երբ ֆոկուսն իր վրա է) և `:disabled` վիճակներով։ Ստեղներ՝ Up/Down-ը տեղափոխում են, Left/Right-ը տեղափոխում են մեկ սյունակով, Home/End, Space-ը փոխարկում է։

## Տե՛ս նաև

- [`Cluster` գրադարանի տեղեկատուում](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) և [RadioButtons](radio-buttons.md), գրադարանի երկուսը
- [Control](control.md), նրա բազային դասը
