<!-- source: 4c2eabd8dc21 -->
# Toast

Möödaminev sõna: väike raamitud kast, mis ütleb, et midagi juhtus — taustal kopeerimine lõppes —, ja kaob ise mõne
sekundi pärast või klõpsu peale. See ei võta kunagi klaviatuuri ega oota vastust; selleks kasutage
klassi [Dialog](dialog.md).

![Hüpikteade pealkirjaga Copy, mis ütleb 12 files copied, ekraani paremas alanurgas](../../en/widgets/shots/toast.svg)

## Märgistuses

Hüpikteade (toast) luuakse siis, kui midagi juhtub, seega pannakse see üles käsitlejast, mitte ei kirjeldata. Aken
võib sellele siiski oma koha anda:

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

`seconds: 0.0` hoiab kirjeldatud hüpikteadet alatiseks. Ise kaduv hüpikteade eemaldataks puust ja märgistusel poleks
järgmisel korral midagi näidata.

## Pythonis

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

Lisage see vidinale, mille kohal seda näidatakse, tavaliselt juurele: `app.root.add(toast)`. Selle kõrgus ja laius on
seotud, mitte omistatud, muidu teeb juure paigutus selle ekraani suuruseks; siduge ka `x` ja `y`, et hoida seda
suuruse muutmisel nurgas. See loeb oma `seconds` alates paigaldamisest ja eemaldab end, kui need mööduvad või sellel
klõpsatakse; andke `gone`-le väljakutsutav objekt, et sellest teada saada, näiteks hüpikteadete virna kokku
nihutamiseks:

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

`dismiss()` võtab selle kohe ära.

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `text` | `""` | Mida see ütleb, ühel real. |
| `title` | `""` | Ülemisel serval, nagu akna pealkiri. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Kui kaua see üleval püsib; `0.0` või vähem tähendab klõpsuni. Ujukomaarv: `seconds=0` lükatakse tagasi. |
| `natural_width` | arvutatud | Kui lai see tahaks olla: tekst, mille kummalgi pool on tühik ja raam, või pealkirja ruum. |
| `gone` | `None` | Kutsutakse välja hüpikteatega, kui see on kadunud. |

Selle kõrgus on 3 rida. Vasakklõps sellel sulgeb selle. Selle värvid on stiililehe `Toast`-reegli omad, Navigatori
teemades vihje omad.

## Vaata ka

- [`Toast` teegi teatmikus](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), teine kast, mis tuleb ja läheb ise
- [Dialog](dialog.md) teate jaoks, mis ootab vastust
