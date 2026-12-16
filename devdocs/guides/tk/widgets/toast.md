<!-- source: 4c2eabd8dc21 -->
# Toast

Geçip barýan söz: bir zadyň bolandygyny, fonda göçürmegiň tamamlanandygyny aýdýan we birnäçe sekuntdan soň ýa-da basylanda özi gidýän kiçijik çarçuwaly guty. Ol hiç haçan klawiaturany almaýar we hiç hili jogaba garaşmaýar; munuň üçin [Dialog](dialog.md) ulanyň.

![Ekranyň aşaky sag burçunda 12 files copied diýýän Copy atly gysga habar](../../en/widgets/shots/toast.svg)

## Belgilemede

Gysga habar (toast) bir zat bolanda döredilýär, şonuň üçin ol yglan edilmän, işleýjiden görkezilýär. Penjire bolsa oňa öz ýerini berip biler:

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

`seconds: 0.0` yglan edilen gysga habary hemişelik saklaýar. Özi giden gysga habar agaçdan aýrylardy we belgilemäniň indiki gezek görkezmäge hiç zady galmazdy.

## Python-da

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

Ony üstünde görkezilýän widjete, adatça köke goşuň: `app.root.add(toast)`. Onuň beýikligi we giňligi baha berlip däl-de, baglanyp berilýär, ýogsa köküň ýerleşişi ony ekran ýaly uly edýär; ölçeg üýtgände-de burçda saklamak üçin `x`-i we `y`-i hem baglaň. Ol `seconds`-yny goşulan (mount) pursatyndan sanaýar we olar geçende ýa-da oňa basylanda özüni aýyrýar; munuň barada eşitmek, olaryň üýşmegini gysyp ýapmak üçin `gone`-a çagyrylýan obýekt beriň:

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

`dismiss()` birini derrew aýyrýar.

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `text` | `""` | Onuň bir setirde aýdýany. |
| `title` | `""` | Penjiräniň ady ýaly, ýokarky gyrada. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Onuň näçe wagt görünip durýandygy; basylýança üçin `0.0` ýa-da ondan az. Float: `seconds=0` ret edilýär. |
| `natural_width` | hasaplanýar | Onuň isleýän giňligi: iki tarapynda boşluk we çarçuwa bilen tekst ýa-da adyň ýeri. |
| `gone` | `None` | Gysga habar gidenden soň onuň bilen çagyrylýar. |

Onuň beýikligi 3 setir. Oňa çep düwme bilen basmak ony aýyrýar. Onuň reňkleri stil tablisasyndaky `Toast` düzgüniniňki, Navigator-yň temalarynda maslahatyňky.

## Şeýle hem serediň

- [`Toast` kitaphana salgylanmasynda](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), özi gelip-gidýän beýleki guty
- Jogaba garaşýan habar üçin [Dialog](dialog.md)
