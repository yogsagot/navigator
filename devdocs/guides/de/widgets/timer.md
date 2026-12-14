<!-- source: 2693d2f09389 -->
# Timer

Ein unsichtbares Widget, das alle `interval` Millisekunden ein `TimerEvent` auslöst, damit das, worin es sitzt, es als
`on_timer` behandelt. Es zeichnet nichts und nimmt keinen Platz ein: Setzen Sie es in einen Baum, und es tickt,
solange es eingehängt ist.

![Ein Dialog, der meldet, dass er in 10 Sekunden schließt, sein Text von einem Timer aktuell gehalten](../../en/widgets/shots/timer.svg)

## In Markup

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

Der Timer ändert eine Eigenschaft, und der daran gebundene Text folgt. Eine `on_timer:`-Zeile im Markup ist eine
Anweisung, die bei jedem Tick ausgeführt wird; um stattdessen eine Methode zu nennen, geben Sie dem Timer eine `id` und
schreiben `on_<id>_timer` in die handgeschriebene Hälfte.

## In Python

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

Ein `TimerEvent` geht wie jedes gesendete Ereignis vom Timer nach außen, sodass das nächste Widget mit `on_timer` es
bekommt; geben Sie `True` zurück, um zu sagen, dass es behandelt ist. Ein Tick wird über die Ereigniswarteschlange
zugestellt, also läuft der Handler in einem Stapel wie der einer Taste, und was er ändert, wird im nächsten Frame
gezeichnet.

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `interval` | `1000` | Millisekunden zwischen Ereignissen. `0` oder weniger hält ihn an; eine Änderung startet die Zählung neu. |

| Ereignis | Handler | Trägt |
|---|---|---|
| `TimerEvent` | `on_timer` | Nichts. |

Er zählt nur, solange er eingehängt ist: ab dem Moment, in dem er in einen laufenden Baum kommt, oder ab dem Start der
Anwendung für einen vorher eingehängten Baum, bis er entfernt wird. Ihn wieder einzusetzen startet eine frische
Zählung. Seine Uhr ist `call_every` der Anwendung; verwenden Sie das direkt für eine Wiederholung, die kein Widget
braucht.

## Siehe auch

- [`Timer` in der Bibliotheksreferenz](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), der sich nach derselben Uhr dreht
- [Ereignisse, Befehle und Tasten](../05-events-commands-keys.md) dazu, wie ein gesendetes Ereignis wandert
