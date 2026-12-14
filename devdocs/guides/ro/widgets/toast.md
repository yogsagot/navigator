<!-- source: 4c2eabd8dc21 -->
# Toast

Un cuvânt în trecere: o mică casetă încadrată, o notificare (toast), care spune că s-a întâmplat ceva, de exemplu că o
copiere în fundal s-a terminat, și dispare singură după câteva secunde sau la un clic. Nu primește niciodată tastatura
și nu așteaptă niciun răspuns; pentru asta, folosiți un [Dialog](dialog.md).

![O notificare cu titlul Copy care spune 12 files copied, în colțul din dreapta jos al ecranului](../../en/widgets/shots/toast.svg)

## În marcaj

O notificare se creează când se întâmplă ceva, așa că este afișată dintr-un handler, nu declarată. O fereastră îi
poate totuși da un loc al ei:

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

`seconds: 0.0` păstrează pentru totdeauna o notificare declarată. Una care ar dispărea singură ar fi scoasă din arbore,
iar marcajul nu ar mai avea nimic de arătat data următoare.

## În Python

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

Adăugați-o la widgetul peste care se afișează, de obicei rădăcina: `app.root.add(toast)`. Înălțimea și lățimea ei sunt
legate, nu atribuite, altfel aranjarea rădăcinii o face cât ecranul; legați și `x` și `y` pentru a o ține într-un colț
la o redimensionare. Își numără `seconds` din momentul în care este montată și se scoate singură când trec sau când
se face clic pe ea; dați lui `gone` un obiect apelabil (callable) pentru a afla de asta, ca să strângeți un teanc de
notificări:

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

`dismiss()` o îndepărtează imediat.

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `text` | `""` | Ce spune, pe o singură linie. |
| `title` | `""` | Pe marginea de sus, ca titlul unei ferestre. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Cât timp rămâne afișată; `0.0` sau mai puțin pentru până la un clic. Un float: `seconds=0` este refuzat. |
| `natural_width` | calculată | Cât de lată ar vrea să fie: textul cu un spațiu și cadrul de fiecare parte, sau spațiul titlului. |
| `gone` | `None` | Apelat cu notificarea după ce aceasta a dispărut. |

Înălțimea ei este de 3 rânduri. Un clic stânga pe ea o închide. Culorile ei sunt cele ale regulii `Toast` din foaia
de stil, în temele Navigator cele ale indiciului.

## Vedeți și

- [`Toast` în referința bibliotecii](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), cealaltă casetă care vine și pleacă singură
- [Dialog](dialog.md) pentru un mesaj care așteaptă un răspuns
