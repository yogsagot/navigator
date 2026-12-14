<!-- source: 78e589ee2582 -->
# ProgressBar

Egy sáv, amely a munka haladtával telik: `value` a `total` értékből, a DOS Navigator mérőkaraktereivel rajzolva, `█`
az elkészült részhez és `▒` a többihez. Olyan hosszú, amilyet az elhelyezője mond; a mellé írt százalékot vagy
darabszámot Önnek kell megírnia.

![Fájlokat másoló párbeszédablak, a sávja kétötödig telt, alatta 40%](../../en/widgets/shots/progress-bar.svg)

## A jelölőnyelvben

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

Kösse a `value` és a `total` értéket ahhoz, ami a munkát számlálja; a sáv újrarajzolódik, valahányszor bármelyik
megváltozik.

## Pythonban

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

A szálon végzett munka egyszerű mezőkbe jelent; ezeket az eseményhurkon másolja át a `value` értékbe (egy időzítővel
vagy egy elküldött eseménnyel), soha nem magából a szálból.

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `value` | `0` | Meddig jutott a munka. |
| `total` | `0` | Meddig tart. A `0` vagy kevesebb üres munka, késznek mutatva. |
| `fraction` | számított | Mennyi készült el, 0-tól 1-ig. |
| `percent` | számított | Egész százalék, lefelé kerekítve: 100 csak a befejezéskor. |

| Stílustulajdonság | Alapérték | Mi ez |
|---|---|---|
| `chars` | `dos` | A karakterek: `dos` (`█▒`) vagy `ascii` (`#.`). |
| `::done` rész | a widget stílusa | Az elkészült rész, hogy egy stíluslap a többitől eltérően színezhesse. |

A magassága alapértelmezés szerint egy sor. Ha nincs saját `tooltip` értéke, az egeret rajta tartva pontosan
megmutatja, mennyi készült el, mennyiből, és mennyi van hátra.

## Lásd még

- [`ProgressBar` a könyvtári referenciában](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) olyan munkához, amelynek a vége nem tudható előre
- [Az eseményhurok](../02-event-loop.md) a szálból való jelentéshez
