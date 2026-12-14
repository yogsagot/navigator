<!-- source: 4c2eabd8dc21 -->
# Toast

Letmá správa: malé orámované okienko, ktoré oznámi, že sa niečo stalo, napríklad že sa dokončilo kopírovanie na
pozadí, a po niekoľkých sekundách alebo po kliknutí samo zmizne. Nikdy neprevezme klávesnicu a nečaká na žiadnu
odpoveď; na to použite [Dialog](dialog.md).

![Vyskakovacie oznámenie s titulkom Copy a textom 12 files copied v pravom dolnom rohu obrazovky](../../en/widgets/shots/toast.svg)

## V značkovaní

Vyskakovacie oznámenie vzniká, keď sa niečo stane, preto sa zobrazuje z obsluhy, a nie deklaruje. Okno mu však môže
dať vlastné miesto:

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

`seconds: 0.0` ponechá deklarované oznámenie natrvalo. Také, ktoré by samo zmizlo, by sa odstránilo zo stromu a
značkovanie by nabudúce nemalo čo zobraziť.

## V Pythone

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

Pridajte ho k widgetu, nad ktorým sa zobrazuje, zvyčajne ku koreňu: `app.root.add(toast)`. Jeho výška a šírka sú
naviazané, nie priradené, inak by ho rozloženie koreňa urobilo veľké ako obrazovka; naviažte aj `x` a `y`, aby pri
zmene veľkosti zostalo v rohu. Svoje `seconds` počíta od pripojenia a odstráni sa, keď uplynú alebo keď naň
kliknete; dajte `gone` volateľný objekt, aby ste sa o tom dozvedeli, napríklad na zhustenie ich stohu:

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

`dismiss()` ho odoberie okamžite.

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `text` | `""` | Čo hovorí, na jednom riadku. |
| `title` | `""` | Na hornom okraji, ako titulok okna. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Ako dlho zostane zobrazené; `0.0` alebo menej znamená do kliknutia. Číslo float: `seconds=0` je odmietnuté. |
| `natural_width` | vypočítaná | Akú šírku by chcelo mať: text s medzerou a rámom z oboch strán alebo miesto pre titulok. |
| `gone` | `None` | Zavolá sa s oznámením, keď zmizne. |

Jeho výška je 3 riadky. Kliknutie ľavým tlačidlom naň ho zruší. Jeho farby sú farby pravidla `Toast` v šablóne
štýlov, v témach Navigatora farby bublinovej nápovedy.

## Pozri tiež

- [`Toast` v referenčnej príručke knižnice](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), ďalšie okienko, ktoré samo prichádza a odchádza
- [Dialog](dialog.md) pre správu, ktorá čaká na odpoveď
