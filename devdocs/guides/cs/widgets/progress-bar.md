<!-- source: 78e589ee2582 -->
# ProgressBar

Pruh, který se plní, jak práce postupuje: `value` z `total`, kreslený znaky ukazatele DOS Navigatoru, `█` pro
hotovou část a `▒` pro zbytek. Je tak dlouhý, jak určí ten, kdo ho umísťuje; procenta nebo počet vedle něj píšete
sami.

![Dialogové okno kopírující soubory, pruh naplněný ze dvou pětin a pod ním 40%](../../en/widgets/shots/progress-bar.svg)

## Ve značkování

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar

#: How far a copy has got.
CopyProgress(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Copying"
    buttons: "none"

    #: Bytes copied so far, and how many there are.
    property done: 0
    property size: 0

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        text: "readme.txt"

    ProgressBar:
        id: bar
        y: 4
        anchors:
            left: 2
            right: 2
        value: root.done
        total: root.size

    StaticText:
        y: 5
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "%d%%" % bar.percent
```

Navažte `value` a `total` na to, co práci počítá; pruh se překreslí, kdykoli se jedno z nich změní.

## V Pythonu

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar


def example() -> Dialog:
    dialog = Dialog(title="Copying", buttons="none", modal_width=40, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=36, text="readme.txt")
    bar = ProgressBar(parent=dialog, x=2, y=4, width=36)
    bar.total = 2_000_000                     # its own values are assigned, not passed
    bar.value = 800_000                       # from the worker's progress, as it goes
    StaticText(parent=dialog, x=2, y=5, width=36, align="center", text=f"{bar.percent}%")
    return dialog
```

Práce prováděná ve vlákně hlásí stav do obyčejných polí; do `value` je kopírujte ve smyčce (časovačem nebo
odeslanou událostí), nikdy přímo z vlákna.

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `value` | `0` | Kam až práce došla. |
| `total` | `0` | Kam až vede. `0` nebo méně je práce bez obsahu, zobrazená jako hotová. |
| `fraction` | vypočítaná | Kolik je hotovo, od 0 do 1. |
| `percent` | vypočítaná | Celá procenta zaokrouhlená dolů: 100 jen po dokončení. |

| Vlastnost stylu | Výchozí | Co to je |
|---|---|---|
| `chars` | `dos` | Znaky: `dos` (`█▒`) nebo `ascii` (`#.`). |
| část `::done` | styl widgetu | Hotová část, aby ji šablona stylů mohla obarvit odlišně od zbytku. |

Jeho výška je ve výchozím stavu jeden řádek. Nemá-li vlastní `tooltip`, ukáže myš, která na něm spočine, přesně kolik
je hotovo, z kolika a kolik zbývá.

## Viz také

- [`ProgressBar` v referenční příručce knihovny](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) pro práci, jejíž konec nelze určit
- [Smyčka událostí](../02-event-loop.md) pro hlášení z vlákna
