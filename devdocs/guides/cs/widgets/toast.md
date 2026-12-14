<!-- source: 4c2eabd8dc21 -->
# Toast

Letmá zpráva: malý zarámovaný rámeček, oznámení (toast), který říká, že se něco stalo, například že skončilo
kopírování na pozadí, a sám zmizí po několika sekundách nebo po kliknutí. Nikdy nepřebírá klávesnici a nečeká na
žádnou odpověď; k tomu použijte [Dialog](dialog.md).

![Oznámení s titulkem Copy a textem 12 files copied, vpravo dole na obrazovce](../../en/widgets/shots/toast.svg)

## Ve značkování

Oznámení vzniká, když se něco stane, proto se zobrazuje z obsluhy, a ne deklaruje. Okno mu přesto může dát vlastní
místo:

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

`seconds: 0.0` ponechá deklarované oznámení natrvalo. Takové, které by zmizelo samo, by bylo odebráno ze stromu a
značkování by příště nemělo co ukázat.

## V Pythonu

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

Přidejte ho k widgetu, nad kterým se zobrazuje, obvykle ke kořeni: `app.root.add(toast)`. Jeho výška a šířka jsou
navázané, ne přiřazené, jinak by ho rozvržení kořene zvětšilo na celou obrazovku; navažte i `x` a `y`, aby při změně
velikosti zůstalo v rohu. Své `seconds` počítá od chvíle, kdy je připojeno, a odebere se samo, když uplynou nebo když
na něj kliknete; chcete-li se o tom dozvědět, například abyste srovnali stoh oznámení, dejte `gone` volatelný objekt:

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

`dismiss()` ho odstraní okamžitě.

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `text` | `""` | Co říká, na jednom řádku. |
| `title` | `""` | Na horním okraji, jako titulek okna. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Jak dlouho zůstane zobrazeno; `0.0` nebo méně znamená až do kliknutí. Desetinné číslo: `seconds=0` je odmítnuto. |
| `natural_width` | vypočítaná | Jak široké by chtělo být: text s mezerou a rámečkem po obou stranách, nebo místo pro titulek. |
| `gone` | `None` | Volá se s oznámením, jakmile zmizelo. |

Jeho výška jsou 3 řádky. Kliknutí levým tlačítkem ho zavře. Jeho barvy jsou barvy pravidla `Toast` v šabloně stylů,
v motivech Navigatoru barvy tipu.

## Viz také

- [`Toast` v referenční příručce knihovny](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), druhý rámeček, který přichází a odchází sám
- [Dialog](dialog.md) pro zprávu, která čeká na odpověď
