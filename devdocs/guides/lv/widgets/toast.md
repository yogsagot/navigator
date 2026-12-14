<!-- source: 4c2eabd8dc21 -->
# Toast

Garāmejošs vārds: mazs ierāmēts lodziņš, kas pasaka, ka kaut kas noticis, piemēram, fonā beigusies kopēšana, un pats pazūd pēc dažām sekundēm vai pēc klikšķa. Tas nekad nesaņem tastatūru un negaida atbildi; tam izmantojiet [Dialog](dialog.md).

![Paziņojums ar virsrakstu Copy un tekstu 12 files copied ekrāna apakšējā labajā stūrī](../../en/widgets/shots/toast.svg)

## Iezīmēšanā

Paziņojumu izveido tad, kad kaut kas notiek, tāpēc to parāda no apstrādātāja, nevis deklarē. Tomēr logs var tam dot savu vietu:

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

`seconds: 0.0` patur deklarētu paziņojumu uz visiem laikiem. Tāds, kas pazustu pats, tiktu noņemts no koka, un iezīmēšanai nākamreiz vairs nebūtu ko rādīt.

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

Pievienojiet to logrīkam, virs kura tas tiek rādīts, parasti saknei: `app.root.add(toast)`. Tā augstums un platums ir piesaistīti, nevis piešķirti, citādi saknes izkārtojums to padara tikpat lielu kā ekrāns; piesaistiet arī `x` un `y`, lai tas paliktu stūrī, mainoties izmēram. Tas skaita savas `seconds` no brīža, kad tiek piemontēts, un noņem sevi, kad tās paiet vai uz tā noklikšķina; dodiet `gone` izsaucamu objektu, lai par to uzzinātu, piemēram, lai saslēgtu to kaudzi:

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

`dismiss()` to noņem nekavējoties.

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `text` | `""` | Ko tas saka, vienā rindā. |
| `title` | `""` | Uz augšējās malas, tāpat kā loga virsraksts. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Cik ilgi tas paliek redzams; `0.0` vai mazāk, lai paliktu līdz klikšķim. Peldošā komata skaitlis: `seconds=0` tiek atteikts. |
| `natural_width` | aprēķināta | Cik plats tas vēlētos būt: teksts ar atstarpi un rāmi katrā pusē vai vieta virsrakstam. |
| `gone` | `None` | Tiek izsaukts ar paziņojumu, kad tas ir pazudis. |

Tā augstums ir 3 rindas. Kreisais klikšķis uz tā to aizver. Tā krāsas ir stila lapas likuma `Toast` krāsas, Navigator tēmās tās pašas, kas rīka padomam.

## Skatīt arī

- [`Toast` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), otrs lodziņš, kas parādās un pazūd pats
- [Dialog](dialog.md) ziņojumam, kas gaida atbildi
