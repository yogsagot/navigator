<!-- source: 2693d2f09389 -->
# Timer

Láthatatlan widget, amely minden `interval` ezredmásodpercben egy `TimerEvent`-et vált ki, hogy amiben ül, azt
`on_timer`-ként kezelje. Semmit sem rajzol és nem foglal helyet: tegye egy fába, és ketyeg, amíg csatlakoztatva van.

![Egy párbeszédablak, amely szerint 10 másodperc múlva bezárul; a szövegét egy időzítő frissíti](../../en/widgets/shots/timer.svg)

## A jelölőnyelvben

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer

#: Says it is closing, and counts down to it.
ClosingSoon(Dialog):
    modal_width: 36
    modal_height: 8
    title: "Update"
    buttons: "ok"

    #: Seconds before it goes.
    property left: 10

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "Closing in %d seconds" % root.left

    Timer:
        interval: 1000
        on_timer: root.left = max(0, root.left - 1)
```

Az időzítő egy tulajdonságot változtat, a hozzá kötött szöveg pedig követi. A jelölésben egy `on_timer:` sor olyan
utasítás, amely minden ketyegéskor lefut; ha helyette metódust akar megnevezni, adjon az időzítőnek `id`-t, és írja a
kézzel írt felébe az `on_<id>_timer`-t.

## Pythonban

<!-- shot: 42x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer


class ClosingSoon(Dialog):
    def __init__(self, seconds: int = 10, **kwargs):
        super().__init__(title="Update", buttons="ok", modal_width=36, modal_height=8, **kwargs)
        self.left = seconds
        self.line = StaticText(parent=self, x=2, y=2, width=32, align="center")
        self.timer = Timer(parent=self)
        self.show()

    def show(self) -> None:
        self.line.text = f"Closing in {self.left} seconds"

    async def on_timer(self, event) -> bool:
        self.left = max(0, self.left - 1)
        self.show()
        return True


def example() -> ClosingSoon:
    return ClosingSoon()
```

A `TimerEvent` az időzítőtől kifelé halad, mint bármely kibocsátott esemény, így a legközelebbi `on_timer`-rel
rendelkező widget kapja meg; adjon vissza `True`-t, ha jelezni akarja, hogy kezelte. A ketyegés az eseménysoron át
érkezik, így a kezelő egy kötegben fut, mint egy billentyűé, és amit megváltoztat, az a következő képkockában
rajzolódik ki.

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `interval` | `1000` | Az események közti ezredmásodpercek. A `0` vagy kevesebb megállítja; a változtatás újraindítja a számlálást. |

| Esemény | Kezelő | Mit visz |
|---|---|---|
| `TimerEvent` | `on_timer` | Semmit. |

Csak csatlakoztatva számol: attól kezdve, hogy élő fához csatlakozik, vagy egy korábban csatlakoztatott fa esetén az
alkalmazás indulásától, egészen az eltávolításáig. Visszatéve friss számlálást kezd. Az órája az alkalmazás
`call_every`-je; olyan ismétléshez, amelyhez nem kell widget, azt használja közvetlenül.

## Lásd még

- [`Timer` a könyvtári referenciában](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), amely ugyanarra az órára forog
- [Események, parancsok és billentyűk](../05-events-commands-keys.md) arról, hogyan halad egy kibocsátott esemény
