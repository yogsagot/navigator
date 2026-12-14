<!-- source: 4c2eabd8dc21 -->
# Toast

Una parola di passaggio: un piccolo riquadro con cornice che dice che è successo qualcosa, che una copia in
background è finita, e che se ne va da solo dopo qualche secondo o con un clic. Non prende mai la tastiera e non
aspetta alcuna risposta; per questo, usa un [Dialog](dialog.md).

![Una notifica (toast) intitolata Copy che dice 12 files copied, in basso a destra sullo schermo](../../en/widgets/shots/toast.svg)

## Nel markup

Una notifica viene creata quando succede qualcosa, quindi la si mostra da un gestore invece di dichiararla. Una
finestra può comunque dargliene un posto suo:

```nml
from navml.widgets.toast import Toast

#: A board with a toast pinned to its bottom right, shown while there is news.
Board:
    #: The last thing that happened; "" for nothing.
    property news: ""

    Toast:
        id: note
        visible: root.news != ""
        text: root.news
        title: "News"
        seconds: 0.0
        width: self.natural_width
        height: 3
        x: max(0, parent.width - self.width - 1)
        y: max(0, parent.height - 3)
```

`seconds: 0.0` tiene per sempre una notifica dichiarata. Una che se ne andasse da sola verrebbe tolta dall'albero, e
il markup non avrebbe più nulla da mostrare la volta successiva.

## In Python

<!-- shot: 44x8 -->
```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def example() -> Toast:
    toast = Toast("12 files copied", title="Copy", seconds=0.0)  # 0: stays up, for the picture
    toast.height = bind(lambda t: 3)            # bound: the root sizes what it holds unless told
    toast.width = bind(lambda t: t.natural_width)
    toast.x = bind(lambda t: max(0, t.parent.width - t.width - 1) if t.parent else 0)
    toast.y = bind(lambda t: max(0, t.parent.height - t.height) if t.parent else 0)
    return toast
```

Aggiungila al widget sopra cui si mostra, di solito la radice: `app.root.add(toast)`. La sua altezza e la sua
larghezza sono collegate, non assegnate, altrimenti il layout della radice la rende grande quanto lo schermo; collega
anche `x` e `y` per tenerla in un angolo attraverso un ridimensionamento. Conta i suoi `seconds` da quando viene
montata, e si toglie da sola quando sono passati o quando riceve un clic; dai a `gone` un callable per saperlo, per
ricompattare una pila di notifiche:

```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def show(root, text):
    toast = Toast(text, title="Done")                # five seconds, then gone
    toast.height = bind(lambda t: 3)
    toast.width = bind(lambda t: t.natural_width)
    toast.x, toast.y = 1, 1
    toast.gone = lambda t: print("gone:", t.text)
    return root.add(toast)
```

`dismiss()` ne toglie una subito.

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `text` | `""` | Ciò che dice, su una riga. |
| `title` | `""` | Sul bordo superiore, come il titolo di una finestra. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Quanto resta visibile; `0.0` o meno per restare fino a un clic. Un float: `seconds=0` viene rifiutato. |
| `natural_width` | calcolato | Quanto vorrebbe essere larga: il testo con uno spazio e la cornice su ogni lato, oppure lo spazio del titolo. |
| `gone` | `None` | Chiamato con la notifica una volta che se n'è andata. |

La sua altezza è di 3 righe. Un clic sinistro su di essa la chiude. I suoi colori sono quelli della regola `Toast` del
foglio di stile, quelli del tooltip nei temi di Navigator.

## Vedi anche

- [`Toast` nel riferimento della libreria](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), l'altro riquadro che va e viene da solo
- [Dialog](dialog.md) per un messaggio che aspetta una risposta
