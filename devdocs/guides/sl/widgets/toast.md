<!-- source: 4c2eabd8dc21 -->
# Toast

Bežna beseda: majhno okvirjeno polje, ki pove, da se je nekaj zgodilo, na primer da se je kopiranje v ozadju
končalo, in samo izgine po nekaj sekundah ali ob kliku. Nikoli ne prevzame tipkovnice in ne čaka na odgovor; za to
uporabite [Dialog](dialog.md).

![Obvestilo (toast) z naslovom Copy, ki pravi 12 files copied, spodaj desno na zaslonu](../../en/widgets/shots/toast.svg)

## V oznakah

Obvestilo nastane, ko se nekaj zgodi, zato ga postavi obravnavalnik, namesto da bi bilo deklarirano. Okno mu vseeno
lahko da lastno mesto:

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

`seconds: 0.0` deklarirano obvestilo obdrži za stalno. Tisto, ki bi izginilo samo, bi bilo odstranjeno iz drevesa, in
oznake naslednjič ne bi imele ničesar več za prikaz.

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

Dodajte ga gradniku, nad katerim se prikaže, običajno korenu: `app.root.add(toast)`. Njegova višina in širina sta
vezani, ne dodeljeni, sicer ga postavitev korena naredi velikega kot zaslon; vežite tudi `x` in `y`, da ostane v kotu
tudi ob spremembi velikosti. Svoje `seconds` šteje od trenutka, ko je vpet, in se odstrani sam, ko pretečejo ali ko ga
kliknete; lastnosti `gone` dajte klicljiv objekt (callable), da izveste zanj, na primer da strnete sklad obvestil:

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

`dismiss()` ga odstrani takoj.

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `text` | `""` | Kar pove, v eni vrstici. |
| `title` | `""` | Na zgornjem robu, kot naslov okna. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Kako dolgo ostane prikazano; `0.0` ali manj pomeni do klika. Število s plavajočo vejico: `seconds=0` je zavrnjeno. |
| `natural_width` | izračunana | Kako široko bi rado bilo: besedilo s presledkom in okvirjem na vsaki strani ali prostor za naslov. |
| `gone` | `None` | Pokliče se z obvestilom, ko je izginilo. |

Visoko je 3 vrstice. Levi klik nanj ga odstrani. Njegove barve so barve pravila `Toast` v slogovni datoteki, v temah
Navigatorja pa barve namiga.

## Glejte tudi

- [`Toast` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), drugo polje, ki pride in gre samo
- [Dialog](dialog.md) za sporočilo, ki čaka na odgovor
