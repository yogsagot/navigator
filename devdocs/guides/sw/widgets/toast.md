<!-- source: 4c2eabd8dc21 -->
# Toast

Neno la kupita: kisanduku kidogo chenye fremu kinachosema kwamba jambo limetokea, unakili wa chinichini umekamilika, na kinaondoka chenyewe baada ya sekunde chache au kwa kubofya. Kamwe hakichukui kibodi na hakisubiri jibu lolote; kwa hilo, tumia [Dialog](dialog.md).

![Arifa fupi yenye kichwa Copy inayosema 12 files copied, kwenye pembe ya chini kulia ya skrini](../../en/widgets/shots/toast.svg)

## Katika markup

Arifa fupi (toast) huundwa jambo linapotokea, kwa hiyo huonyeshwa kutoka kwenye kishughulikiaji badala ya kutangazwa. Hata hivyo dirisha linaweza kuipa mahali pake lenyewe:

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

`seconds: 0.0` huibakiza toast iliyotangazwa daima. Ile ambayo iliondoka yenyewe ingeondolewa kwenye mti, na markup isingekuwa na kitu cha kuonyesha mara inayofuata.

## Katika Python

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

Iongeze kwenye wijeti inayoonyeshwa juu yake, kwa kawaida mzizi: `app.root.add(toast)`. Urefu na upana wake hufungwa (bind), hayakabidhiwi, la sivyo muundo wa mzizi huifanya kuwa kubwa kama skrini; funga `x` na `y` pia ili kuiweka kwenye pembe wakati ukubwa unapobadilishwa. Huhesabu `seconds` zake tangu inapopachikwa (mount), na hujiondoa zinapopita au inapobofywa; ipe `gone` kitu kinachoweza kuitwa (callable) ili kupata habari, ili kufunga pengo katika rundo lao:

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

`dismiss()` huiondoa moja mara moja.

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `text` | `""` | Inachosema, kwenye mstari mmoja. |
| `title` | `""` | Kwenye ukingo wa juu, kama kichwa cha dirisha kilivyo. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Inakaa muda gani; `0.0` au chini kwa hadi ibofywe. Ni float: `seconds=0` inakataliwa. |
| `natural_width` | iliyokokotolewa | Upana ambao ingependa kuwa nao: maandishi pamoja na nafasi na fremu kila upande, au nafasi ya kichwa. |
| `gone` | `None` | Huitwa pamoja na toast baada ya kuondoka. |

Urefu wake ni safu 3. Kubofya kushoto juu yake huiondoa. Rangi zake ni za kanuni ya `Toast` katika laha ya mitindo, za kidokezo katika mandhari za Navigator.

## Tazama pia

- [`Toast` katika marejeo ya maktaba](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), kisanduku kingine kinachokuja na kuondoka chenyewe
- [Dialog](dialog.md) kwa ujumbe unaosubiri jibu
