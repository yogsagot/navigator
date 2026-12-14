<!-- source: 4c2eabd8dc21 -->
# Toast

Egy futó üzenet: egy kis keretes doboz, amely közli, hogy valami történt, például befejeződött egy háttérben futó
másolás, és néhány másodperc után vagy egy kattintásra magától eltűnik. Soha nem kapja meg a billentyűzetet, és
nem vár válaszra; arra egy [Dialog](dialog.md) való.

![Egy Copy című felugró értesítés „12 files copied” szöveggel, a képernyő jobb alsó sarkában](../../en/widgets/shots/toast.svg)

## A jelölőnyelvben

Egy értesítés akkor készül, amikor valami történik, ezért deklarálás helyett egy kezelőből teszik ki. Egy ablak
mégis adhat neki saját helyet:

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

A `seconds: 0.0` egy deklarált értesítést véglegesen megtart. Az, amelyik magától eltűnt, kikerülne a fából, és a
jelölésnek legközelebb nem maradna mit megmutatnia.

## Pythonban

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

Adja hozzá ahhoz a widgethez, amely fölött megjelenik, általában a gyökérhez: `app.root.add(toast)`. A magassága és a
szélessége kötött, nem értékadással megadott, különben a gyökér elrendezése akkorára teszi, mint a képernyő; az `x`
és az `y` értéket is kösse, hogy átméretezéskor is a sarokban maradjon. A `seconds` értékét a csatlakoztatásától
számolja, és eltávolítja magát, ha az letelt, vagy ha rákattintanak; adjon a `gone` tulajdonságnak egy hívható
objektumot, hogy értesüljön róla, és összezárhassa az egymásra rakott értesítéseket:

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

A `dismiss()` azonnal eltünteti.

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `text` | `""` | Amit mond, egy sorban. |
| `title` | `""` | A felső élen, ahogy egy ablak címe. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Meddig marad kint; `0.0` vagy kevesebb esetén a kattintásig. Lebegőpontos szám: a `seconds=0` értéket elutasítja. |
| `natural_width` | számított | Milyen széles szeretne lenni: a szöveg mindkét oldalán egy szóközzel és a kerettel, vagy a cím helye. |
| `gone` | `None` | Meghívódik az értesítéssel, miután eltűnt. |

A magassága 3 sor. Egy bal kattintás rajta eltünteti. A színei a stíluslap `Toast` szabályáéi, a Navigator
témáiban a tippéi.

## Lásd még

- [`Toast` a könyvtári referenciában](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), a másik doboz, amely magától jön és megy
- [Dialog](dialog.md) olyan üzenethez, amely válaszra vár
