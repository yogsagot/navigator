<!-- source: 4c2eabd8dc21 -->
# Toast

Un avís de pas: un quadret amb marc que diu que ha passat alguna cosa, que ha acabat una còpia en segon pla, i que
se'n va tot sol al cap d'uns segons o amb un clic. No pren mai el teclat ni espera cap resposta; per a això feu servir
un [Dialog](dialog.md).

![Una notificació titulada Copy que diu 12 files copied, a baix a la dreta de la pantalla](../../en/widgets/shots/toast.svg)

## En marcatge

Una notificació es crea quan passa alguna cosa, de manera que s'aixeca des d'un gestor en lloc de declarar-la. Tot i
així, una finestra li pot donar un lloc propi:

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

`seconds: 0.0` manté per sempre una notificació declarada. Una que se n'anés tota sola es trauria de l'arbre, i el
marcatge no tindria res per mostrar la vegada següent.

## En Python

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

Afegiu-la al giny sobre el qual es mostra, normalment l'arrel: `app.root.add(toast)`. L'alçada i l'amplada es
vinculen, no s'assignen, o la disposició de l'arrel la fa tan gran com la pantalla; vinculeu també `x` i `y` per
mantenir-la en un racó quan es canviï la mida. Compta els seus `seconds` des que es munta, i es treu ella mateixa quan
han passat o quan s'hi fa clic; doneu a `gone` un objecte cridable per saber-ho, per tancar els buits d'una pila de
notificacions:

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

`dismiss()` en treu una immediatament.

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `text` | `""` | El que diu, en una sola línia. |
| `title` | `""` | A la vora de dalt, com el títol d'una finestra. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Quant de temps es queda; `0.0` o menys perquè es quedi fins que s'hi faci clic. Un float: `seconds=0` es refusa. |
| `natural_width` | calculat | L'amplada que voldria tenir: el text amb un espai i el marc a cada costat, o l'espai del títol. |
| `gone` | `None` | Es crida amb la notificació un cop se n'ha anat. |

La seva alçada és de 3 files. Un clic esquerre a sobre la tanca. Els seus colors són els de la regla `Toast` del full
d'estils; als temes de Navigator, els de la indicació emergent.

## Vegeu també

- [`Toast` a la referència de la biblioteca](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), l'altre quadre que ve i se'n va tot sol
- [Dialog](dialog.md) per a un missatge que espera una resposta
