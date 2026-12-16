<!-- source: 4c2eabd8dc21 -->
# Toast

Orð í framhjáhlaupi: lítill innrammaður kassi sem segir að eitthvað hafi gerst, til dæmis að afritun í bakgrunni hafi
lokið, og hverfur sjálfur eftir nokkrar sekúndur eða við smell. Hann tekur aldrei lyklaborðið og bíður ekki eftir
neinu svari; til þess skaltu nota [Dialog](dialog.md).

![Tilkynning (toast) með titlinum Copy sem segir 12 files copied, neðst til hægri á skjánum](../../en/widgets/shots/toast.svg)

## Í ívafi

Tilkynning verður til þegar eitthvað gerist, svo að hún er sett upp úr meðhöndlara frekar en lýst. Gluggi getur samt
gefið henni eigin stað:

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

`seconds: 0.0` heldur lýstri tilkynningu uppi fyrir fullt og allt. Sú sem hyrfi sjálf yrði fjarlægð úr trénu og
ívafið hefði ekkert eftir til að sýna næst.

## Í Python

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

Bættu henni við viðmótshlutann sem hún birtist yfir, yfirleitt rótina: `app.root.add(toast)`. Hæð hennar og breidd
eru bundnar, ekki gefin gildi, annars gerir uppröðun rótarinnar hana jafnstóra skjánum; bindu `x` og `y` líka til að
halda henni í horni þegar stærð breytist. Hún telur `seconds` sínar frá því að hún er tengd inn (mounted) og
fjarlægir sig sjálf þegar þær eru liðnar eða smellt er á hana; gefðu `gone` kallanlegt fall til að frétta af því,
til dæmis til að þétta stafla af þeim:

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

`dismiss()` tekur eina burt strax.

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `text` | `""` | Það sem hún segir, á einni línu. |
| `title` | `""` | Á efri brúninni, eins og titill glugga. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Hve lengi hún er uppi; `0.0` eða minna þar til smellt er. Fleytitala: `seconds=0` er hafnað. |
| `natural_width` | reiknað | Hve breið hún vildi vera: textinn með bili og ramma hvorum megin, eða rými titilsins. |
| `gone` | `None` | Kallað á það með tilkynningunni þegar hún er horfin. |

Hæð hennar er 3 raðir. Vinstri smellur á hana lætur hana hverfa. Litir hennar eru úr reglunni `Toast` í stílblaðinu,
litir ábendingarinnar í þemum Navigator.

## Sjá einnig

- [`Toast` í uppflettiriti forritasafns](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), hinn kassinn sem kemur og fer sjálfur
- [Dialog](dialog.md) fyrir skilaboð sem bíða eftir svari
