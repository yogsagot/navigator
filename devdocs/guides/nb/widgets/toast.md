<!-- source: 4c2eabd8dc21 -->
# Toast

En kort beskjed: en liten boks med ramme som sier at noe har skjedd, at en kopiering i bakgrunnen er ferdig, og som
forsvinner av seg selv etter noen sekunder eller ved et klikk. Den tar aldri tastaturet og venter ikke på noe svar;
til det bruker du en [Dialog](dialog.md).

![En toast med tittelen Copy som sier 12 files copied, nederst til høyre på skjermen](../../en/widgets/shots/toast.svg)

## I markering

En toast lages når noe skjer, så den settes opp fra en behandler i stedet for å deklareres. Et vindu kan likevel gi
en toast en egen plass:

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

`seconds: 0.0` beholder en deklarert toast for godt. En som forsvant av seg selv, ville bli fjernet fra treet, og
markeringen ville ikke ha noe igjen å vise neste gang.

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

Legg den til widgeten den vises over, vanligvis roten: `app.root.add(toast)`. Høyden og bredden er bundet, ikke
tilordnet, ellers gjør rotens oppsett den like stor som skjermen; bind også `x` og `y` for å holde den i et hjørne når
størrelsen endres. Den teller sine `seconds` fra den monteres, og fjerner seg selv når de er gått eller den blir
klikket; gi `gone` noe som kan kalles for å få vite om det, for å tette en stabel av dem:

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

`dismiss()` tar en bort med en gang.

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `text` | `""` | Det den sier, på én linje. |
| `title` | `""` | På den øverste kanten, slik et vindus tittel er. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Hvor lenge den blir stående; `0.0` eller mindre for til den klikkes. Et flyttall: `seconds=0` avvises. |
| `natural_width` | beregnet | Hvor bred den vil være: teksten med et mellomrom og rammen på hver side, eller plassen tittelen trenger. |
| `gone` | `None` | Kalles med toasten når den er borte. |

Høyden er 3 rader. Et venstreklikk på den avviser den. Fargene er `Toast`-regelens i stilarket, verktøytipsets i
Navigators temaer.

## Se også

- [`Toast` i bibliotekreferansen](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), den andre boksen som kommer og går av seg selv
- [Dialog](dialog.md) for en melding som venter på et svar
