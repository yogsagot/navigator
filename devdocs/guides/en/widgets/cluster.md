# Cluster

What a column of [check boxes](check-boxes.md) and a column of [radio buttons](radio-buttons.md) have in common,
Turbo Vision's `TCluster`: a [Control](control.md) that paints its own items, each a caption with a mark in front,
moves among them with the arrows and answers every item's letter. Subclass it for a choice with a rule of its own;
what an item's mark shows and what Space does to it are the subclass's whole difference.

![A dialog where two toppings out of five can be picked; with two picked, the rest are greyed](shots/cluster.svg)

## In markup

A subclass written in Python is placed in markup like the library's clusters, `items` translated as theirs are:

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

Import your own class in its place (`from myapp.picks import Picks`) once it is in a module of its own.

## In Python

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

The base does the rest: the arrows pass over a greyed item, a click or a letter does not take one, and the marks come
from the application's look (`[X]`, `(•)`, or boxes). A cluster shorter than its items runs on into a second column.

A type selector matches by class name over the whole hierarchy, so `Cluster::item:disabled` already greys the items
it cannot take; its colours are its own to give, here in the dialog's cluster colours:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Subclass `CheckBoxes` instead and you inherit its look as well.

## What a subclass overrides

| Method | The base's answer | What it decides |
|---|---|---|
| `chosen(index)` | `False` | Whether the item is on. |
| `toggle(index)` | nothing | What Space, a click or the item's letter does. |
| `mark_index(index)` | `1` if chosen, else `0` | Which of the five marks it shows: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | The states the `::mark` part is styled by. |
| `item_enabled(index)` | its `enable_mask` bit | Whether it can be chosen. |

## Properties

| Property | Default | What it is |
|---|---|---|
| `items` | `[]` | The captions, each with an optional `~letter~`. |
| `value` | `0` | What is chosen; its meaning is the subclass's (a bit an item, an index). |
| `sel` | `0` | Which item the keyboard is on. Moving it is not choosing. |
| `enable_mask` | `-1` | A bit an item: a cleared bit greys it. |
| `tooltips` | `[]` | One an item, in step with `items`; `""` falls back to the cluster's `tooltip`. |
| `look` (style) | `auto` | The marks: `auto` follows the application, or a set by name. |

Parts: `::item`, `::mark` and `::shortcut`, with `:selected` (the keyboard's item while focused) and `:disabled`.
Keys: Up/Down move, Left/Right move a column, Home/End, Space toggles.

## See also

- [`Cluster` in the reference](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) and [RadioButtons](radio-buttons.md), the library's two
- [Control](control.md), its base
