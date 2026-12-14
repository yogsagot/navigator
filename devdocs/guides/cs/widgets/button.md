<!-- source: c05477d6bb32 -->
# Button

Stisknutelný obdélník s popiskem uprostřed a stínem z polovičních bloků: `TButton` z Turbo Vision, jak jej kreslí DOS
Navigator. `►` a `◄` označují tlačítko, které by stiskla klávesa Enter. Po stisknutí si vyžádá svůj příkaz `command`,
nebo vyšle kliknutí.

![Dialogové okno s tlačítkem Browse vedle pole, nad tlačítky OK a Cancel](../../en/widgets/shots/button.svg)

## Ve značkování

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

Tlačítko je dva řádky vysoké (líc a stín) a o jeden sloupec širší než jeho líc. `on_click:` je jednořádková obsluha;
bez takového řádku dojde kliknutí na potomka s `id` do pythonové poloviny jako `on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## V Pythonu

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

Tlačítko, které místo vyslání kliknutí spouští příkaz, jej dostane jako `command=`: třídu nebo instanci příkazu, která
se vyžádá tak, jak by ji vyžádala klávesa nebo položka nabídky.

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `text` | `""` | Popisek s jedním úsekem `~A~`, který označuje písmeno, jež tlačítko stiskne. |
| `default` | `False` | Zda toto tlačítko stiskne Enter odkudkoli v dialogovém okně. Jedno na dialogové okno. |
| `command` | `None` | Třída nebo instance příkazu, která se po stisknutí vyžádá; `None` místo toho vyšle kliknutí. |
| `flat` | `False` | Kreslí se bez stínu a líc vyplní celý obdélník: malé jednořádkové tlačítko vedle řádku. |
| `down` | `False` | Zda se kreslí stisknuté: držené myší nebo mezerníkem. |

## Události a klávesy

| Událost | Kdy |
|---|---|
| `ClickEvent` (`on_click`) | Stisknuto klávesou Enter, mezerníkem, svou kombinací Alt+písmeno nebo kliknutím, a nemá `command` |

| Klávesa | Co dělá |
|---|---|
| Enter, Space | Stiskne je; mezerník klikne, až je uvolněn |
| Alt+písmeno | Převezme klávesnici a stiskne je, odkudkoli v dialogovém okně |
| Left, Up, Right, Down | Klávesnice přejde na sousední tlačítko řady |

Kliknutí přijde, když se tlačítko myši uvolní nad ním. Jeho tip (tooltip) jmenuje klávesy, které je stisknou.

## Viz také

- [`Button` v referenční příručce knihovny](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Dialogová okna a ovládací prvky](../09-dialogs-and-controls.md), [Události, příkazy a klávesy](../05-events-commands-keys.md)
