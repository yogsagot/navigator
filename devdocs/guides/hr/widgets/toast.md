<!-- source: 4c2eabd8dc21 -->
# Toast

Usputna poruka: malen uokviren okvir koji javlja da se nešto dogodilo, da je završilo kopiranje u pozadini, i nestaje
sam nakon nekoliko sekundi ili na klik. Ova skočna obavijest (toast) nikad ne uzima tipkovnicu i ne čeka odgovor; za
to koristite [Dialog](dialog.md).

![Obavijest s naslovom Copy koja javlja 12 files copied, dolje desno na zaslonu](../../en/widgets/shots/toast.svg)

## U označavanju

Obavijest nastaje kad se nešto dogodi, pa se postavlja iz rukovatelja, a ne deklarira. Prozor joj ipak može dati
vlastito mjesto:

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

`seconds: 0.0` zadržava deklariranu obavijest zauvijek. Ona koja bi nestala sama bila bi uklonjena iz stabla, i
označavanje sljedeći put ne bi imalo što prikazati.

## U Pythonu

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

Dodajte je widgetu iznad kojeg se prikazuje, obično korijenu: `app.root.add(toast)`. Njezina su visina i širina
vezane, a ne dodijeljene, inače bi je raspored korijena učinio velikom kao zaslon; vežite i `x` i `y` da ostane u
kutu kroz promjenu veličine. Svoje `seconds` broji od trenutka kad je montirana i uklanja se sama kad prođu ili kad
se na nju klikne; dajte `gone` pozivljivi objekt (callable) da biste za to saznali, recimo da zbijete hrpu
obavijesti:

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

`dismiss()` je uklanja odmah.

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `text` | `""` | Što kaže, u jednom retku. |
| `title` | `""` | Na gornjem rubu, kao naslov prozora. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Koliko dugo ostaje; `0.0` ili manje za „do klika“. Broj s pomičnim zarezom: `seconds=0` se odbija. |
| `natural_width` | izračunato | Koliko bi široka htjela biti: tekst s razmakom i okvirom sa svake strane, ili prostor za naslov. |
| `gone` | `None` | Poziva se s obaviješću nakon što je nestala. |

Visoka je 3 retka. Lijevi klik na nju uklanja je. Njezine su boje one pravila `Toast` u stilskoj tablici, u temama
Navigatora boje savjeta.

## Vidi također

- [`Toast` u referentnom priručniku knjižnice](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), drugi okvir koji dolazi i odlazi sam
- [Dialog](dialog.md) za poruku koja čeka odgovor
