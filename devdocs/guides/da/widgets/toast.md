<!-- source: 4c2eabd8dc21 -->
# Toast

En flygtig besked: en lille boks med ramme, der siger, at noget er sket, at en kopiering i baggrunden er færdig, og
som forsvinder af sig selv efter et par sekunder eller ved et klik. Den tager aldrig tastaturet og venter ikke på
noget svar; brug en [Dialog](dialog.md) til det.

![En toast med titlen Copy, der siger 12 files copied, nederst til højre på skærmen](../../en/widgets/shots/toast.svg)

## I markup

En toast laves, når noget sker, så den sættes op fra en handler i stedet for at blive erklæret. Et vindue kan stadig
give en toast sin egen plads:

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

`seconds: 0.0` beholder en erklæret toast for altid. En, der forsvandt af sig selv, ville blive fjernet fra træet, og
markuppen ville ikke have noget tilbage at vise næste gang.

## I Python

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

Føj den til den widget, den vises over, som regel roden: `app.root.add(toast)`. Dens højde og bredde er bundet, ikke
tildelt, ellers gør rodens layout den lige så stor som skærmen; bind også `x` og `y` for at holde den i et hjørne, når
størrelsen ændres. Den tæller sine `seconds` fra det øjeblik, den monteres, og fjerner sig selv, når de er gået, eller
når der klikkes på den; giv `gone` en callable for at få besked om det, så en stak af dem kan rykke sammen:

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

`dismiss()` fjerner en med det samme.

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `text` | `""` | Hvad den siger, på én linje. |
| `title` | `""` | På den øverste kant, som et vindues titel. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Hvor længe den bliver stående; `0.0` eller mindre for indtil der klikkes. Et float: `seconds=0` afvises. |
| `natural_width` | beregnet | Hvor bred den gerne vil være: teksten med et mellemrum og rammen på hver side, eller titlens plads. |
| `gone` | `None` | Kaldes med toasten, når den er forsvundet. |

Dens højde er 3 rækker. Et venstreklik på den lukker den. Dens farver er `Toast`-reglens i stylesheetet, tooltippets i
Navigators temaer.

## Se også

- [`Toast` i biblioteksreferencen](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), den anden boks, der kommer og går af sig selv
- [Dialog](dialog.md) til en besked, der venter på et svar
