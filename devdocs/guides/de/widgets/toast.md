<!-- source: 4c2eabd8dc21 -->
# Toast

Eine vorübergehende Mitteilung: ein kleines gerahmtes Feld, das meldet, dass etwas geschehen ist, etwa dass eine
Kopie im Hintergrund fertig ist, und das nach ein paar Sekunden oder bei einem Klick von selbst verschwindet. Es
nimmt nie die Tastatur und wartet auf keine Antwort; dafür verwenden Sie einen [Dialog](dialog.md).

![Ein Toast mit dem Titel Copy und dem Text 12 files copied, unten rechts auf dem Bildschirm](../../en/widgets/shots/toast.svg)

## In Markup

Ein Toast entsteht, wenn etwas geschieht, deshalb wird er aus einem Handler angezeigt statt deklariert. Ein Fenster
kann einem trotzdem einen eigenen Platz geben:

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

`seconds: 0.0` behält einen deklarierten Toast dauerhaft. Einer, der von selbst verschwände, würde aus dem Baum
entfernt, und das Markup hätte beim nächsten Mal nichts mehr anzuzeigen.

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

Fügen Sie ihn dem Widget hinzu, über dem er erscheint, meist der Wurzel: `app.root.add(toast)`. Seine Höhe und
Breite sind gebunden, nicht zugewiesen, sonst macht ihn das Layout der Wurzel so groß wie den Bildschirm; binden Sie
auch `x` und `y`, damit er über eine Größenänderung hinweg in einer Ecke bleibt. Er zählt seine `seconds` ab dem
Einhängen und entfernt sich selbst, wenn sie verstrichen sind oder er angeklickt wird; geben Sie `gone` ein
Callable, um davon zu erfahren, etwa um einen Stapel davon aufrücken zu lassen:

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

`dismiss()` entfernt einen sofort.

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `text` | `""` | Was er sagt, in einer Zeile. |
| `title` | `""` | Auf der oberen Kante, wie der Titel eines Fensters. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Wie lange er stehen bleibt; `0.0` oder weniger für bis zu einem Klick. Ein Float: `seconds=0` wird abgewiesen. |
| `natural_width` | berechnet | Wie breit er gern wäre: der Text mit einem Leerzeichen und dem Rahmen auf jeder Seite, oder der Platz für den Titel. |
| `gone` | `None` | Wird mit dem Toast aufgerufen, sobald er verschwunden ist. |

Seine Höhe beträgt 3 Zeilen. Ein Linksklick darauf schließt ihn. Seine Farben sind die der Regel `Toast` im
Stylesheet, in Navigators Themes die des Tooltips.

## Siehe auch

- [`Toast` in der Bibliotheksreferenz](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), das andere Feld, das von selbst kommt und geht
- [Dialog](dialog.md) für eine Meldung, die auf eine Antwort wartet
