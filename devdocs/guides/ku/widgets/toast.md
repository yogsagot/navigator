<!-- source: 4c2eabd8dc21 -->
# Toast

Gotineke derbasbûyî: qutiyeke biçûk bi çarçove ku dibêje tiştek qewimî, kopiyeke li paşxaneyê qediya, û piştî çend
çirkeyan an bi tikandinekê bi xwe diçe. Ew qet klavyeyê nagire û li benda tu bersivê namîne; ji bo wê,
[Dialog](dialog.md)-ekê bi kar bîne.

![Toast-ek (agahdariya kurt) bi sernavê Copy ku dibêje 12 files copied, li binê rastê yê ekranê](../../en/widgets/shots/toast.svg)

## Di nîşankirinê de

Toast dema ku tiştek diqewime tê çêkirin, ji ber vê yekê ew ji handler-ekê tê nîşandan, ne ku tê danasîn. Lê dîsa
jî pace dikare cihekî xwe bide yekê:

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

`seconds: 0.0` toast-eke danasîn her û her dihêle. Yeka ku bi xwe biçûya dê ji darê were rakirin, û nîşankirin dê
careke din tiştek nemaya ku nîşan bide.

## Di Python-ê de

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

Wê li widgeta ku li ser wê xuya dibe zêde bike, bi gelemperî root: `app.root.add(toast)`. Bilindahî û firehiya wê
têne girê dan, ne dayîn, an na rêzkirina root-ê wê bi qasî ekranê mezin dike; `x` û `y`-yê jî girê bide da ku di
guhertina mezinahiyê de wê di goşeyekê de bihêle. Ew `seconds`-ên xwe ji dema ku mount dibe dijmêre, û dema ew
derbas dibin an lê tê tikandin xwe radike; fonksiyoneke bangkirî bide `gone`-ê da ku pê bihesî, ji bo girtina
valahiya stack-eke wan:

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

`dismiss()` yekê di cih de radike.

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `text` | `""` | Tiştê ku dibêje, li ser rêzekê. |
| `title` | `""` | Li ser qeraxa jorîn, wek sernavê paceyekê. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Çiqas dimîne; `0.0` an kêmtir heta ku lê were tikandin. Float-ek: `seconds=0` nayê qebûlkirin. |
| `natural_width` | hesabkirî | Ew dixwaze çiqas fireh be: nivîs bi valahiyekê û çarçoveyê li her du aliyan, an cihê sernavê. |
| `gone` | `None` | Dema toast çû bi wê tê gazîkirin. |

Bilindahiya wê 3 rêz e. Tikandineke çepê li ser wê wê radike. Rengên wê yên rêbaza `Toast` di pelê şêwazan de ne, di
temayên Navigator de yên şîretê.

## Binêre jî

- [`Toast` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), qutiya din a ku bi xwe tê û diçe
- [Dialog](dialog.md) ji bo peyameke ku li benda bersivê dimîne
