<!-- source: 4c2eabd8dc21 -->
# Toast

Een voorbijgaand bericht: een klein omkaderd vak dat zegt dat er iets is gebeurd, dat een kopie op de achtergrond klaar is, en dat na een paar seconden of bij een klik vanzelf verdwijnt. Het neemt nooit het toetsenbord en wacht op geen antwoord; gebruik daarvoor een [Dialog](dialog.md).

![Een toast met de titel Copy die "12 files copied" zegt, rechtsonder op het scherm](../../en/widgets/shots/toast.svg)

## In opmaak

Een toast wordt gemaakt wanneer er iets gebeurt, dus hij wordt vanuit een handler getoond in plaats van gedeclareerd. Een venster kan er nog steeds een eigen plaats voor geven:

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

`seconds: 0.0` houdt een gedeclareerde toast voorgoed. Een die vanzelf verdween zou uit de boom worden verwijderd, en de opmaak zou de volgende keer niets meer te tonen hebben.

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

Voeg hem toe aan de widget waarboven hij verschijnt, meestal de root: `app.root.add(toast)`. Zijn hoogte en breedte worden gebonden, niet toegewezen, anders maakt de lay-out van de root hem zo groot als het scherm; bind ook `x` en `y` om hem bij een andere schermgrootte in een hoek te houden. Hij telt zijn `seconds` vanaf het moment dat hij gekoppeld wordt, en verwijdert zichzelf wanneer die verstreken zijn of erop wordt geklikt; geef `gone` een callable om dat te horen, om een stapel ervan aan te laten sluiten:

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

`dismiss()` haalt er een meteen weg.

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `text` | `""` | Wat hij zegt, op één regel. |
| `title` | `""` | Op de bovenrand, zoals de titel van een venster. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Hoe lang hij blijft staan; `0.0` of minder voor tot er wordt geklikt. Een float: `seconds=0` wordt geweigerd. |
| `natural_width` | berekend | Hoe breed hij zou willen zijn: de tekst met aan elke kant een spatie en het kader, of de ruimte voor de titel. |
| `gone` | `None` | Wordt aangeroepen met de toast zodra die verdwenen is. |

Zijn hoogte is 3 rijen. Een linkerklik erop laat hem verdwijnen. Zijn kleuren zijn die van de regel `Toast` in de stylesheet, in de thema's van Navigator die van de tooltip.

## Zie ook

- [`Toast` in de bibliotheekreferentie](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), het andere vak dat vanzelf komt en gaat
- [Dialog](dialog.md) voor een bericht dat op een antwoord wacht
