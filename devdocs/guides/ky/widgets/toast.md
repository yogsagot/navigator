<!-- source: 4c2eabd8dc21 -->
# Toast

Өтүп кетүүчү сөз: бир нерсе болгонун, мисалы фондогу көчүрүү бүткөнүн айткан жана бир нече секунддан кийин же
чыкылдатканда өзү кетүүчү кичинекей рамкалуу кутуча — калкып чыкма билдирүү (toast). Ал эч качан клавиатураны албайт
жана эч кандай жоопту күтпөйт; ал үчүн [Dialog](dialog.md) колдонуңуз.

![Экрандын төмөнкү оң бурчундагы, Copy деген аталышы бар, 12 files copied деп айткан билдирүү](../../en/widgets/shots/toast.svg)

## Белгилөөдө

Билдирүү бир нерсе болгондо түзүлөт, ошондуктан ал жарыяланбайт, иштеткичтен чыгарылат. Бирок терезе ага өз ордун
бере алат:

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

`seconds: 0.0` жарыяланган билдирүүнү биротоло калтырат. Өзү кетип калган билдирүү дарактан алынып салынмак, жана
белгилөөдө кийинки жолу көрсөтө турган эч нерсе калбайт.

## Python'до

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

Аны ал үстүнөн көрүнө турган виджетке кошуңуз, адатта тамырга: `app.root.add(toast)`. Анын бийиктиги жана туурасы
байланыштырылат, маани ыйгарылбайт, болбосо тамырдын жайгаштыруусу аны экрандай чоң кылат; өлчөм өзгөргөндө да бурчта
калышы үчүн `x` менен `y`'ти да байланыштырыңыз. Ал өзүнүн `seconds`'ун орнотулган убактан тартып эсептейт жана алар
өткөндө же аны чыкылдатышканда өзүн алып салат; бул тууралуу билүү үчүн, мисалы алардын тизмегин жыйноо үчүн, `gone`'го
чакырыла турган объект бериңиз:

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

`dismiss()` билдирүүнү ошол замат алып салат.

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `text` | `""` | Анын айтканы, бир сапта. |
| `title` | `""` | Үстүңкү четте, терезенин аталышы сыяктуу. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Канча убакыт көрүнүп турат; чыкылдатылганга чейин болсо `0.0` же андан аз. Калкыма чекиттүү сан: `seconds=0` четке кагылат. |
| `natural_width` | эсептелет | Ал кандай тууралыкта болгусу келет: эки жагында боштук жана рамка менен текст, же аталышка керектүү орун. |
| `gone` | `None` | Билдирүү кеткенден кийин аны менен чакырылат. |

Анын бийиктиги 3 сап. Аны сол баскыч менен чыкылдатуу аны жабат. Анын түстөрү стилдер таблицасындагы `Toast`
эрежесиникине, Navigator'дун темаларында кеңештикине барабар.

## Ошондой эле караңыз

- [`Toast` китепкананын маалымдамасында](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), өзү келип-кетүүчү дагы бир кутуча
- жоопту күткөн билдирүү үчүн [Dialog](dialog.md)
