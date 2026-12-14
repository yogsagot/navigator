<!-- source: 4c2eabd8dc21 -->
# Toast

Өтпелі хабар, қалқымалы хабарландыру (toast): бірдеңе болғанын, мысалы, фондағы көшіру аяқталғанын хабарлайтын шағын жақтаулы қорапша, ол бірнеше секундтан кейін немесе шерткенде өзі жоғалады. Ол ешқашан пернетақтаны алмайды және ешбір жауап күтпейді; ол үшін [Dialog](dialog.md) пайдаланыңыз.

![Экранның оң жақ төменгі бұрышындағы Copy деген тақырыбы бар, 12 files copied деп жазылған хабарландыру](../../en/widgets/shots/toast.svg)

## Белгілеуде

Хабарландыру бірдеңе болғанда жасалады, сондықтан ол жарияланбайды, өңдеуіштен көрсетіледі. Бірақ терезе оған өзінің тұрақты орнын бере алады:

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

`seconds: 0.0` жарияланған хабарландыруды біржола қалдырады. Өзі жоғалған хабарландыру ағаштан алынып тасталар еді де, белгілеуде келесі жолы көрсететін ештеңе қалмас еді.

## Python-да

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

Оны үстінде көрсетілетін виджетке, әдетте түбірге қосыңыз: `app.root.add(toast)`. Оның биіктігі мен ені меншіктелмей, байланады, әйтпесе түбірдің орналасуы оны экрандай үлкен етеді; өлшем өзгергенде бұрышта қалуы үшін `x` пен `y` мәндерін де байлаңыз. Ол өзінің `seconds` уақытын орнатылған (mount) сәттен бастап санайды және уақыт өткенде немесе оны шерткенде өзін алып тастайды; бұл туралы білу үшін, мысалы, хабарландырулар бағанасын жинақтау үшін, `gone` қасиетіне шақырылатын нысан беріңіз:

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

`dismiss()` хабарландыруды бірден алып тастайды.

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `text` | `""` | Оның айтатыны, бір жолда. |
| `title` | `""` | Терезенің тақырыбы сияқты, үстіңгі жиекте. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Қанша уақыт көрініп тұрады; шерткенге дейін тұруы үшін `0.0` немесе одан кіші. Нақты сан (float): `seconds=0` қабылданбайды. |
| `natural_width` | есептеледі | Ол қаншалықты ен болғысы келеді: екі жағында бос орын мен жақтауы бар мәтін немесе тақырыпқа керек орын. |
| `gone` | `None` | Хабарландыру жоғалғаннан кейін оның өзімен шақырылады. |

Оның биіктігі 3 жол. Оны тінтуірдің сол жақ батырмасымен шерту оны жабады. Оның түстері -- стильдер кестесіндегі `Toast` ережесінікі, Navigator-дың тақырыптарында қалқымалы кеңестікі.

## Сондай-ақ қараңыз

- [`Toast` кітапхана анықтамалығында](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), өздігінен пайда болып, жоғалатын басқа қорапша
- Жауап күтетін хабар үшін [Dialog](dialog.md)
