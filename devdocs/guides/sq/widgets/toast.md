<!-- source: 4c2eabd8dc21 -->
# Toast

Një fjalë kalimtare: një kuti e vogël me kornizë që thotë se ndodhi diçka, se mbaroi një kopjim në sfond, dhe ikën
vetë pas disa sekondash ose me një klikim. Ai kurrë nuk merr tastierën dhe nuk pret asnjë përgjigje; për këtë,
përdorni një [Dialog](dialog.md).

![Një njoftim me titullin Copy që thotë 12 files copied, poshtë djathtas në ekran](../../en/widgets/shots/toast.svg)

## Në shënjim

Një njoftim krijohet kur ndodh diçka, prandaj shfaqet nga një trajtues dhe jo deklarohet. Megjithatë, një dritare
mund t'i japë një të tillë një vend të vetin:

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

`seconds: 0.0` e mban përgjithmonë një njoftim të deklaruar. Një njoftim që iku vetë do të hiqej nga pema, dhe
shënjimit nuk do t'i mbetej asgjë për të treguar herën tjetër.

## Në Python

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

Shtojeni te widget-i mbi të cilin shfaqet, zakonisht rrënja: `app.root.add(toast)`. Lartësia dhe gjerësia e tij
lidhen, nuk caktohen, përndryshe paraqitja e rrënjës e bën sa ekrani; lidhini edhe `x` dhe `y` për ta mbajtur në një
cep gjatë një ndryshimi madhësie. Ai i numëron `seconds` e tij që kur montohet, dhe heq veten kur ato kalojnë ose kur
klikohet; jepini `gone` një funksion të thirrshëm për ta marrë vesh, për të afruar një grumbull të tillë njoftimesh:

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

`dismiss()` e heq një njoftim menjëherë.

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `text` | `""` | Çfarë thotë, në një rresht. |
| `title` | `""` | Në skajin e sipërm, ashtu si titulli i një dritareje. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Sa kohë qëndron; `0.0` ose më pak për deri në klikim. Një float: `seconds=0` refuzohet. |
| `natural_width` | e llogaritur | Sa i gjerë do të donte të ishte: teksti me një hapësirë dhe kornizën në secilën anë, ose hapësira e titullit. |
| `gone` | `None` | Thirret me njoftimin pasi ai ka ikur. |

Lartësia e tij është 3 rreshta. Një klikim i majtë mbi të e largon. Ngjyrat e tij janë ato të rregullit `Toast` në
fletën e stilit, ato të këshillës në temat e Navigator.

## Shihni edhe

- [`Toast` në referencën e bibliotekës](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), kutia tjetër që vjen dhe ikën vetë
- [Dialog](dialog.md) për një mesazh që pret një përgjigje
