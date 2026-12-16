<!-- source: 4c2eabd8dc21 -->
# Toast

Хабари гузаро: қуттии хурди чаҳорчӯбадор, ки мегӯяд чизе рух дод, масалан нусхабардорӣ дар замина тамом шуд, ва пас
аз чанд сония ё бо зер кардан худ аз худ меравад. Он ҳеҷ гоҳ клавиатураро намегирад ва ҷавоб интизор намешавад; барои
ин [Dialog](dialog.md)-ро истифода баред.

![Паёми пайдошаванда (toast) бо унвони Copy, ки мегӯяд 12 files copied, дар кунҷи рости поёнии экран](../../en/widgets/shots/toast.svg)

## Дар нишонагузорӣ

Паём вақте сохта мешавад, ки чизе рух медиҳад, бинобар ин он аз коркардкунанда нишон дода мешавад, на эълон
карда мешавад. Аммо тиреза метавонад ба он ҷойи худашро диҳад:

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

`seconds: 0.0` паёми эълоншударо барои ҳамеша нигоҳ медорад. Паёме, ки худ аз худ рафт, аз дарахт хориҷ карда
мешуд ва нишонагузорӣ дафъаи дигар чизе барои нишон додан намедошт.

## Дар Python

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

Онро ба виҷете илова кунед, ки бар болои он нишон дода мешавад, одатан решаи дарахт: `app.root.add(toast)`. Баландӣ
ва паҳнои он пайваст карда мешаванд, на таъин, вагарна ҷойгиркунии реша онро ба андозаи экран калон мекунад; `x` ва
`y`-ро низ пайваст кунед, то он ҳангоми тағйири андоза дар кунҷ бимонад. Он `seconds`-и худро аз лаҳзаи васл
шуданаш ҳисоб мекунад ва вақте ки онҳо гузаштанд ё ба он зер карданд, худро хориҷ мекунад; ба `gone` объекти
даъватшаванда (callable) диҳед, то аз ин огоҳ шавед, масалан барои пай дар пай кардани як тӯда паёмҳо:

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

`dismiss()` паёмро дарҳол мебарад.

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `text` | `""` | Он чи мегӯяд, дар як сатр. |
| `title` | `""` | Дар канори болоӣ, мисли унвони тиреза. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Чӣ қадар намоён мемонад; `0.0` ё камтар то зер кардан. Адади касрӣ: `seconds=0` рад карда мешавад. |
| `natural_width` | ҳисобшаванда | Чӣ қадар васеъ будан мехоҳад: матн бо фосила ва чаҳорчӯба аз ду тараф, ё ҷойи унвон. |
| `gone` | `None` | Пас аз рафтани паём бо худи он даъват карда мешавад. |

Баландии он 3 сатр аст. Бо тугмаи чапи муш зер кардан онро мебарад. Рангҳои он аз қоидаи `Toast` дар ҷадвали
услубҳо мебошанд, дар мавзӯъҳои Navigator рангҳои маслиҳат.

## Инчунин нигаред

- [`Toast` дар маълумотномаи китобхона](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), қуттии дигаре, ки худ аз худ меояд ва меравад
- [Dialog](dialog.md) барои паёме, ки ҷавоб интизор мешавад
