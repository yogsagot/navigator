<!-- source: ced21dbcbf18 -->
# ScrollBar

Una barra con una freccia a ciascuna estremità e un cursore della barra che mostra dove si trova una vista all'interno
di qualcosa di più lungo di sé: il `TScrollBar` di Turbo Vision. È un appiglio per il mouse e non prende mai la
tastiera; i tasti li ha la vista che le sta accanto. Un [ListViewer](list-viewer.md) ne ha già una; questa pagina è per
una vista tua.

![Una barra di scorrimento verticale e una orizzontale in una finestra di dialogo](../../en/widgets/shots/scroll-bar.svg)

## Nel markup

**Una barra di scorrimento emette un evento anziché spostarsi da sé.** Un clic, un trascinamento o la rotellina
sollevano uno `ScrollEvent` che porta il valore richiesto; il proprietario decide, e sposta la barra (e la sua vista)
impostando `value`:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar

#: A page of a long text, and the bar beside it.
PageDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Page"

    ScrollBar:
        id: bar
        y: 1
        width: 1
        height: 7
        anchors:
            right: 1
        maximum: 100
        page: 10
        on_scroll: bar.value = event.value
```

Un `value` collegato (`value: parent.top`) è la forma consueta: il gestore sposta invece ciò a cui è collegato.

## In Python

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar, ScrollEvent


def example() -> Dialog:
    dialog = Dialog(title="Page", modal_width=40, modal_height=12)
    down = ScrollBar(parent=dialog, x=37, y=1, width=1, height=7, maximum=100, value=40, page=10)
    ScrollBar(parent=dialog, x=2, y=5, width=30, height=1, orientation="horizontal", maximum=100, value=75, page=10)

    async def scrolled(event: ScrollEvent) -> bool:
        down.value = event.value      # the owner decides; the bar does not move itself
        return True

    down.on_scroll = scrolled
    return dialog
```

`await bar.scroll_to(value)` chiede la stessa cosa da codice: emette, e non sposta nulla.

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` oppure `horizontal`. |
| `value` | `0` | Dove comincia la vista, da 0 a `maximum`. |
| `maximum` | `0` | Il `value` più grande. Zero: nulla da scorrere, una guida piena e nessun cursore della barra. |
| `page` | `1` | Di quanto sposta un clic sulla guida, e quanto è lungo il cursore della barra disegnato. |
| `step` | `1` | Di quanto sposta un clic su una freccia. |

| Proprietà di stile | Predefinito | Che cos'è |
|---|---|---|
| `chars` | quelli del terminale | Con quali caratteri sono disegnati le frecce, la guida e il cursore della barra. |

Le sue parti sono `arrow` e `thumb`, perché un foglio di stile possa colorarle diversamente dalla guida.

## Eventi e mouse

| Evento | Porta | Quando |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: dove l'utente ha chiesto di andare | Un clic, un trascinamento del cursore della barra, la rotellina |

- Una pressione su una freccia avanza di `step`, sulla guida di `page`, ed entrambe si ripetono finché il pulsante resta
  premuto sopra la parte premuta.
- Una pressione sul cursore della barra lo trascina: la barra cattura il mouse fino al rilascio.
- La rotellina sposta di tre passi a scatto.

## Vedi anche

- [`ScrollBar` nel riferimento della libreria](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Eventi, comandi e tasti](../05-events-commands-keys.md)
