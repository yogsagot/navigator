<!-- source: 2693d2f09389 -->
# Timer

Un widget invisibile che solleva un `TimerEvent` ogni `interval` millisecondi, che ciò in cui si trova gestisce come
`on_timer`. Non disegna nulla e non occupa spazio: mettilo in un albero e ticchetta finché è montato.

![Una finestra di dialogo che dice che si chiude tra 10 secondi, con il testo aggiornato da un timer](../../en/widgets/shots/timer.svg)

## Nel markup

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

Il timer cambia una proprietà, e il testo collegato a essa la segue. Una riga `on_timer:` nel markup è un'istruzione
eseguita a ogni tick; per indicare invece un metodo, dai al timer un `id` e scrivi `on_<id>_timer` nella metà scritta a
mano.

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

Un `TimerEvent` va verso l'esterno a partire dal timer come ogni evento emesso, quindi lo riceve il widget più vicino
con `on_timer`; restituisci `True` per dire che è gestito. Un tick viene consegnato attraverso la coda degli eventi,
quindi il gestore viene eseguito in un lotto come quello di un tasto, e ciò che cambia viene disegnato nel frame
successivo.

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `interval` | `1000` | Millisecondi tra un evento e l'altro. `0` o meno lo ferma; una modifica fa ripartire il conteggio. |

| Evento | Gestore | Porta |
|---|---|---|
| `TimerEvent` | `on_timer` | Nulla. |

Conta solo mentre è montato: da quando entra in un albero attivo, o da quando l'applicazione si avvia per un albero
montato prima, finché non viene rimosso. Rimetterlo al suo posto fa partire un conteggio nuovo. Il suo orologio è il
`call_every` dell'applicazione; usalo direttamente per una ripetizione che non ha bisogno di un widget.

## Vedi anche

- [`Timer` nel riferimento della libreria](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), che gira con lo stesso orologio
- [Eventi, comandi e tasti](../05-events-commands-keys.md) per come viaggia un evento emesso
