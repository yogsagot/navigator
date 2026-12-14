<!-- source: 4c2eabd8dc21 -->
# Toast

Trumpas pranešimas: mažas įrėmintas langelis, sakantis, kad kažkas įvyko, pavyzdžiui, baigėsi kopijavimas fone, ir
pats išnykstantis po kelių sekundžių arba spustelėjus. Jis niekada negauna klaviatūros ir nelaukia jokio atsakymo;
tam naudokite [Dialog](dialog.md).

![Iššokantis pranešimas su antrašte Copy, sakantis 12 files copied, apatiniame dešiniajame ekrano kampe](../../en/widgets/shots/toast.svg)

## Žymėjime

Iššokantis pranešimas sukuriamas, kai kas nors įvyksta, todėl jis parodomas iš apdorojimo funkcijos, o ne aprašomas.
Vis dėlto langas gali skirti jam savo vietą:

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

`seconds: 0.0` aprašytą pranešimą palieka visam laikui. Pats išnykęs pranešimas būtų pašalintas iš medžio, ir kitą
kartą žymėjimas nebeturėtų ką rodyti.

## Python kalba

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

Pridėkite jį prie valdiklio, virš kurio jis rodomas, paprastai prie šakninio: `app.root.add(toast)`. Jo aukštis ir
plotis yra susieti, o ne priskirti, nes kitaip šakninio valdiklio išdėstymas jį padarytų tokio dydžio kaip ekranas;
susiekite ir `x` bei `y`, kad keičiant dydį jis liktų kampe. Savo `seconds` jis skaičiuoja nuo prijungimo ir pats
pasišalina, kai jos praeina arba jį spustelėjus; kad apie tai sužinotumėte, pavyzdžiui, norėdami suglaudinti jų
krūvą, priskirkite `gone` iškviečiamą objektą:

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

`dismiss()` pašalina pranešimą iš karto.

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `text` | `""` | Ką jis sako, vienoje eilutėje. |
| `title` | `""` | Viršutiniame krašte, kaip lango pavadinimas. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Kiek laiko jis rodomas; `0.0` ar mažiau – kol bus spustelėtas. Slankiojo kablelio skaičius: `seconds=0` atmetama. |
| `natural_width` | apskaičiuojama | Kokio pločio jis norėtų būti: tekstas su tarpu ir rėmeliu iš abiejų pusių arba vieta pavadinimui. |
| `gone` | `None` | Iškviečiama su pranešimu, kai jis išnyksta. |

Jo aukštis – 3 eilutės. Spustelėjimas kairiuoju mygtuku jį uždaro. Jo spalvos yra stilių lapo `Toast` taisyklės,
Navigator temose – patarimo spalvos.

## Taip pat žr.

- [`Toast` bibliotekos žinyne](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), kitas langelis, kuris pats atsiranda ir išnyksta
- [Dialog](dialog.md) pranešimui, kuris laukia atsakymo
