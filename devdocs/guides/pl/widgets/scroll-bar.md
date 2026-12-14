<!-- source: ced21dbcbf18 -->
# ScrollBar

Pasek ze strzałką na każdym końcu i suwakiem, który pokazuje, gdzie widok znajduje się w czymś dłuższym od siebie:
`TScrollBar` z Turbo Vision. Służy myszy i nigdy nie przejmuje klawiatury; klawisze ma widok obok niego.
[ListViewer](list-viewer.md) ma go już wbudowanego; ta strona dotyczy własnego widoku.

![Pionowy i poziomy pasek przewijania w oknie dialogowym](../../en/widgets/shots/scroll-bar.svg)

## W znacznikach

**Pasek przewijania emituje zdarzenie, zamiast sam się przesuwać.** Kliknięcie, przeciągnięcie lub kółko myszy
zgłasza `ScrollEvent` z żądaną wartością; decyduje właściciel, który przesuwa pasek (i jego widok), ustawiając
`value`:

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

Zwykły kształt to powiązane `value` (`value: parent.top`): procedura obsługi przesuwa wtedy to, z czym jest ono
powiązane.

## W Pythonie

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

`await bar.scroll_to(value)` prosi o to samo z kodu: emituje zdarzenie i niczego nie przesuwa.

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` lub `horizontal`. |
| `value` | `0` | Gdzie zaczyna się widok, od 0 do `maximum`. |
| `maximum` | `0` | Największa wartość `value`. Zero: nie ma czego przewijać, pełna ścieżka i brak suwaka. |
| `page` | `1` | O ile przesuwa kliknięcie w ścieżkę i jak długi jest rysowany suwak. |
| `step` | `1` | O ile przesuwa kliknięcie w strzałkę. |

| Właściwość stylu | Domyślnie | Co to jest |
|---|---|---|
| `chars` | terminala | Z jakich znaków rysowane są strzałki, ścieżka i suwak. |

Jego części to `arrow` i `thumb`, żeby arkusz stylów mógł je pokolorować inaczej niż ścieżkę.

## Zdarzenia i mysz

| Zdarzenie | Niesie | Kiedy |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: dokąd użytkownik chciał przejść | Kliknięcie, przeciągnięcie suwaka, kółko myszy |

- Naciśnięcie strzałki przesuwa o `step`, ścieżki o `page`, i oba się powtarzają, dopóki przycisk jest trzymany nad
  naciśniętą częścią.
- Naciśnięcie suwaka go przeciąga: pasek przejmuje mysz aż do zwolnienia przycisku.
- Kółko myszy przesuwa o trzy kroki na jeden ząbek.

## Zobacz też

- [`ScrollBar` w dokumentacji biblioteki](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Zdarzenia, polecenia i klawisze](../05-events-commands-keys.md)
