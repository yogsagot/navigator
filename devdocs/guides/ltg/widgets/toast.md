<!-- source: 4c2eabd8dc21 -->
# Toast

Garamejūšs vuords: mozs lūdzeņš ruomī, kas pasoka, ka kaut kas nūtics, pīvadumam, ka beidzēs kopiešona fonā, i aizīt pats piec dažom sekundem voi piec klikšķa. Jis nikod napajem tastaturu i nagaida nikaidys atbiļdis; tam lītojit [Dialog](dialog.md).

![Īsziņa ar parakstu Copy, kas soka 12 files copied, ekrana lobajā apakšejā styurī](../../en/widgets/shots/toast.svg)

## Īzeimēšonā

Īsziņa teik izveiduota, kod kaut kas nūteik, tuo ka jū paruoda nu apstruoduotuoja, a na deklarej. Lūgs tūmār var jai dūt sovu vītu:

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

`seconds: 0.0` deklarātu īsziņu patur iz vysim laikim. Taidu, kura aizguoja pati, nūjimtu nu kūka, i īzeimēšonai nabyutu kuo ruodeit nuokamā reizē.

## Python kodā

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

Pīlicit jū lūgreikam, kuram viersā jei ruodama, parostai saknei: `app.root.add(toast)`. Juos augstums i plotums ir pīsaisteiti, a na pīškierti, cytaiž saknis izkuortuojums jū padora tik lelu kai ekrans; pīsaistit ari `x` i `y`, kab jei palyktu styurī ari piec izmāra maiņys. Jei skaita sovys `seconds` nu tuo breiža, kod jei tykuse pīmontāta, i nūjem pati sevi, kod jos paīt voi kod iz juos nūklikšķynoj; dūdit `gone` izsaucamū objektu, kab par tū dabuotu ziņu, pīvadumam, kab sabeidātu jūs kaudzi:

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

`dismiss()` nūjem jū uzreiz.

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `text` | `""` | Kū jei soka, vīnā rindā. |
| `title` | `""` | Iz viersejuo kraja, kai lūga viersroksts. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Cik ilgi jei palīk; `0.0` voi mozuok — cikom nūklikšķynuos. Decimalskaitlis: `seconds=0` teik atraideits. |
| `natural_width` | aprēķinuots | Cik plota jei gribātu byut: teksts ar atstarpi i ruomi obejuos pusēs, voi vīta viersrokstam. |
| `gone` | `None` | Teik izsaukts ar īsziņu, kod jei aizguojuse. |

Juos augstums ir 3 rindys. Kreisais klikšķs iz juos jū nūjem. Juos kruosys ir stilu lopys `Toast` nūteikuma kruosys, Navigator temuos — padūma kruosys.

## Verīs ari

- [`Toast` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), ūtrys lūdzeņš, kurs atīt i aizīt pats
- [Dialog](dialog.md) viestejumam, kurs gaida atbiļdi
