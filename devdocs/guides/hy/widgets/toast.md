<!-- source: 4c2eabd8dc21 -->
# Toast

Անցողիկ խոսք․ փոքր, շրջանակով տուփ, որն ասում է, որ ինչ-որ բան է տեղի ունեցել, օրինակ՝ ֆոնային պատճենումն ավարտվել է, և ինքն իրեն անհետանում է մի քանի վայրկյանից կամ մկնիկով սեղմելիս։ Այս ծանուցումը (toast) երբեք ստեղնաշարը չի վերցնում և պատասխանի չի սպասում․ դրա համար օգտագործեք [Dialog](dialog.md)։

![Copy վերնագրով ծանուցում՝ 12 files copied գրությամբ, էկրանի ներքևի աջ անկյունում](../../en/widgets/shots/toast.svg)

## Նշագրման մեջ

Ծանուցումը ստեղծվում է, երբ ինչ-որ բան է տեղի ունենում, ուստի այն ցուցադրվում է մշակիչից, ոչ թե հայտարարվում։ Պատուհանը, այնուամենայնիվ, կարող է նրան իր սեփական տեղը տալ․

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

`seconds: 0.0`-ն հայտարարված ծանուցումը պահում է ընդմիշտ։ Ինքն իրեն անհետացած ծանուցումը կհեռացվեր ծառից, և նշագրումը հաջորդ անգամ ցույց տալու ոչինչ չէր ունենա։

## Python-ում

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

Ավելացրեք այն այն վիջեթին, որի վրա այն ցուցադրվում է, սովորաբար՝ արմատին՝ `app.root.add(toast)`։ Նրա բարձրությունը և լայնությունը կապված են, ոչ թե վերագրված, այլապես արմատի դասավորությունը այն կդարձնի էկրանի չափ․ կապեք նաև `x`-ը և `y`-ը, որպեսզի չափափոխման ընթացքում այն մնա անկյունում։ Այն իր `seconds`-ը հաշվում է մոնտաժվելու պահից և ինքն իրեն հեռացնում է, երբ դրանք անցնում են կամ երբ այն սեղմում են․ `gone`-ին տվեք կանչելի օբյեկտ՝ դրա մասին իմանալու համար, որպեսզի փակեք ծանուցումների կույտի բացը․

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

`dismiss()`-ը ծանուցումն անմիջապես հեռացնում է։

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `text` | `""` | Ինչ է այն ասում՝ մեկ տողով։ |
| `title` | `""` | Վերին եզրի վրա, ինչպես պատուհանի վերնագիրը։ |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Որքան է այն մնում էկրանին․ `0.0` կամ պակաս՝ մինչև սեղմելը։ Float է․ `seconds=0`-ն մերժվում է։ |
| `natural_width` | հաշվարկվող | Որքան լայն կուզենար լինել՝ տեքստը՝ երկու կողմից բացատով և շրջանակով, կամ վերնագրի համար անհրաժեշտ տեղը։ |
| `gone` | `None` | Կանչվում է ծանուցման հետ, երբ այն անհետացել է։ |

Նրա բարձրությունը 3 շարք է։ Մկնիկի ձախ սեղմումը նրա վրա այն փակում է։ Նրա գույները ոճերի աղյուսակում `Toast` կանոնինն են, Navigator-ի թեմաներում՝ հուշման գույները։

## Տե՛ս նաև

- [`Toast` գրադարանի տեղեկատուում](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md)՝ մյուս տուփը, որը գալիս և գնում է ինքն իրեն
- [Dialog](dialog.md)՝ պատասխանի սպասող հաղորդագրության համար
