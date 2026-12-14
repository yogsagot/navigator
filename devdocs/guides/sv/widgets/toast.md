<!-- source: 4c2eabd8dc21 -->
# Toast

Ett kort besked: en liten inramad ruta som säger att något hände, att en kopiering i bakgrunden blev klar, och som
försvinner av sig själv efter några sekunder eller vid ett klick. Den tar aldrig tangentbordet och väntar inte på
något svar; för det, använd en [Dialog](dialog.md).

![En avisering med titeln Copy som säger 12 files copied, längst ned till höger på skärmen](../../en/widgets/shots/toast.svg)

## I märkspråket

En avisering (toast) skapas när något händer, så den visas från en hanterare snarare än deklareras. Ett fönster kan ändå ge
en avisering en egen plats:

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

`seconds: 0.0` behåller en deklarerad avisering för gott. En som försvann av sig själv skulle tas bort ur trädet, och
märkspråket skulle inte ha något kvar att visa nästa gång.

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

Lägg till den i widgeten som den visas över, oftast roten: `app.root.add(toast)`. Dess höjd och bredd binds, tilldelas
inte, annars gör rotens layout den lika stor som skärmen; bind också `x` och `y` för att hålla den i ett hörn när
storleken ändras. Den räknar sina `seconds` från det att den monteras och tar bort sig själv när de har gått eller när
man klickar på den; ge `gone` ett anropbart objekt för att få veta det, så att en stapel av dem kan slutas ihop:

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

`dismiss()` tar bort en på en gång.

## Egenskaper

| Egenskap | Standard | Vad det är |
|---|---|---|
| `text` | `""` | Vad den säger, på en rad. |
| `title` | `""` | På överkanten, som ett fönsters titel. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Hur länge den visas; `0.0` eller mindre för tills man klickar. Ett flyttal: `seconds=0` avvisas. |
| `natural_width` | beräknat | Hur bred den vill vara: texten med ett blanksteg och ramen på var sida, eller det titeln behöver. |
| `gone` | `None` | Anropas med aviseringen när den har försvunnit. |

Dess höjd är 3 rader. Ett vänsterklick på den stänger den. Dess färger är regeln `Toast` i formatmallen, i Navigators
teman verktygstipsets.

## Se även

- [`Toast` i biblioteksreferensen](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), den andra rutan som kommer och går av sig själv
- [Dialog](dialog.md) för ett meddelande som väntar på ett svar
