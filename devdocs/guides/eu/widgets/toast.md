<!-- source: 4c2eabd8dc21 -->
# Toast

Igarotzen den ohar bat: zerbait gertatu dela esaten duen koadro markodun txiki bat (atzeko planoko kopia bat amaitu da, adibidez), eta berez joaten dena segundo batzuen buruan edo klik batekin. Ez du inoiz teklatua hartzen eta ez du erantzunik itxaroten; horretarako, erabili [Dialog](dialog.md) bat.

![Copy izenburua duen jakinarazpena, «12 files copied» dioena, pantailaren beheko eskuineko izkinan](../../en/widgets/shots/toast.svg)

## Markaketan

Jakinarazpena zerbait gertatzen denean sortzen da, beraz kudeatzaile batetik jartzen da, ez deklaratuz. Hala ere, leiho batek bere toki propio bat eman diezaioke:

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

`seconds: 0.0` balioak deklaratutako jakinarazpena betiko mantentzen du. Berez joango litzatekeena zuhaitzetik kenduko litzateke, eta markaketak ez luke ezer izango hurrengoan erakusteko.

## Pythonen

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

Gehitu haren gainean erakusten den widgetari, normalean erroari: `app.root.add(toast)`. Haren altuera eta zabalera lotuta daude, ez esleituta; bestela, erroaren antolamenduak pantaila bezain handi egingo luke. Lotu `x` eta `y` ere, tamaina-aldaketa batean izkina batean mantentzeko. Muntatzen den unetik zenbatzen ditu bere `seconds`, eta bere burua kentzen du igarotzen direnean edo klik egiten zaionean; eman `gone` propietateari deigarri bat (callable) horren berri izateko, haien pila bat elkartzeko:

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

`dismiss()` metodoak berehala kentzen du bat.

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `text` | `""` | Esaten duena, lerro bakarrean. |
| `title` | `""` | Goiko ertzean, leiho baten izenburua bezala. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Zenbat denbora gelditzen den; `0.0` edo gutxiago, klik egin arte. Float bat: `seconds=0` baztertu egiten da. |
| `natural_width` | kalkulatua | Zein zabal izan nahiko lukeen: testua, alde bakoitzean zuriune bat eta markoa dituela, edo izenburuaren lekua. |
| `gone` | `None` | Jakinarazpenarekin deitzen da hura joan ondoren. |

Haren altuera 3 errenkada da. Haren gaineko ezkerreko klik batek baztertu egiten du. Haren koloreak estilo-orriko `Toast` arauarenak dira, Navigator-en gaietan aholkuarenak.

## Ikusi hauek ere

- [`Toast` liburutegiaren erreferentzian](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), berez etorri eta joaten den beste koadroa
- [Dialog](dialog.md), erantzun baten zain dagoen mezu baterako
