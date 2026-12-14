<!-- source: 312ba75240ee -->
# Cluster

To, co łączy kolumnę [pól wyboru](check-boxes.md) i kolumnę [przycisków opcji](radio-buttons.md), czyli `TCluster`
z Turbo Vision: [Control](control.md), który sam rysuje swoje elementy, każdy jako podpis poprzedzony znacznikiem,
porusza się między nimi strzałkami i odpowiada na literę każdego elementu. Podklasę tworzy się dla wyboru z własną
regułą; cała różnica podklasy to, co pokazuje znacznik elementu i co robi z nim spacja.

![Okno dialogowe, w którym można wybrać dwa dodatki z pięciu; gdy wybrano dwa, pozostałe są wyszarzone](../../en/widgets/shots/cluster.svg)

## W znacznikach

Podklasę napisaną w Pythonie umieszcza się w znacznikach tak jak klastry z biblioteki, a jej `items` są tłumaczone
tak samo jak ich:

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

Gdy własna klasa trafi do osobnego modułu, należy zaimportować ją w tym miejscu (`from myapp.picks import Picks`).

## W Pythonie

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

Resztę robi klasa bazowa: strzałki omijają wyszarzony element, kliknięcie ani litera go nie wybierają, a znaczniki
pochodzą z wyglądu aplikacji (`[X]`, `(•)` albo pola). Klaster niższy niż liczba jego elementów przechodzi do drugiej
kolumny.

Selektor typu dopasowuje nazwę klasy w całej hierarchii, więc `Cluster::item:disabled` już wyszarza elementy, których
nie można wybrać; kolory klaster nadaje sam, tu w kolorach klastrów okna dialogowego:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Tworząc zamiast tego podklasę `CheckBoxes`, dziedziczy się również jej wygląd.

## Co przesłania podklasa

| Metoda | Odpowiedź bazy | O czym decyduje |
|---|---|---|
| `chosen(index)` | `False` | Czy element jest włączony. |
| `toggle(index)` | nic | Co robi spacja, kliknięcie lub litera elementu. |
| `mark_index(index)` | `1` gdy wybrany, inaczej `0` | Który z pięciu znaczników pokazuje: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Stany, według których stylowana jest część `::mark`. |
| `item_enabled(index)` | jego bit w `enable_mask` | Czy można go wybrać. |

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `items` | `[]` | Podpisy, każdy z opcjonalnym oznaczeniem litery `~letter~`. |
| `value` | `0` | To, co wybrano; jego znaczenie określa podklasa (bit na element, indeks). |
| `sel` | `0` | Element, na którym jest klawiatura. Przesunięcie go nie jest wyborem. |
| `enable_mask` | `-1` | Bit na element: wyzerowany bit go wyszarza. |
| `tooltips` | `[]` | Jedna na element, równolegle do `items`; `""` oznacza powrót do `tooltip` klastra. |
| `look` (styl) | `auto` | Znaczniki: `auto` idzie za aplikacją, albo zestaw wskazany nazwą. |

Części: `::item`, `::mark` i `::shortcut`, ze stanami `:selected` (element klawiatury, gdy klaster ma fokus)
i `:disabled`. Klawisze: Up/Down przesuwają, Left/Right przesuwają o kolumnę, Home/End, spacja przełącza.

## Zobacz też

- [`Cluster` w dokumentacji biblioteki](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) i [RadioButtons](radio-buttons.md), dwa klastry z biblioteki
- [Control](control.md), jego klasa bazowa
