<!-- source: 4c2eabd8dc21 -->
# Toast

Un aviso pasaxeiro: unha pequena caixa con marco que di que pasou algo, que rematou unha copia en segundo plano, e que
desaparece por si soa ao cabo duns segundos ou cun clic. Nunca toma o teclado e non espera ningunha resposta; para
iso, use un [Dialog](dialog.md).

![Unha notificación titulada Copy que di 12 files copied, abaixo á dereita da pantalla](../../en/widgets/shots/toast.svg)

## En marcado

Unha notificación créase cando pasa algo, así que se mostra desde un manexador en vez de declararse. Aínda así, unha
xanela pode darlle un sitio propio:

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

`seconds: 0.0` mantén para sempre unha notificación declarada. Unha que desaparecese por si soa quitaríase da árbore,
e o marcado non tería nada que mostrar a vez seguinte.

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

Engádaa ao widget sobre o que se mostra, normalmente a raíz: `app.root.add(toast)`. A súa altura e o seu ancho están
vinculados, non asignados, ou a disposición da raíz faríaa tan grande coma a pantalla; vincule tamén `x` e `y` para
mantela nunha esquina ao redimensionar. Conta os seus `seconds` desde que se monta, e quítase a si mesma cando
pasan ou cando se fai clic nela; dea a `gone` un invocable para saber cando, e así pechar o oco nunha pila delas:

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

`dismiss()` quita unha de inmediato.

## Propiedades

| Propiedade | Por defecto | Que é |
|---|---|---|
| `text` | `""` | O que di, nunha liña. |
| `title` | `""` | No bordo superior, como o título dunha xanela. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Canto tempo permanece; `0.0` ou menos para ata que se faga clic. Un float: `seconds=0` rexéitase. |
| `natural_width` | calculado | O ancho que querería ter: o texto cun espazo e o marco a cada lado, ou o que precise o título. |
| `gone` | `None` | Chámase coa notificación unha vez que desapareceu. |

A súa altura é de 3 filas. Un clic esquerdo enriba dela péchaa. As súas cores son as da regra `Toast` da folla de
estilos; nos temas de Navigator, as da axuda emerxente.

## Vexa tamén

- [`Toast` na referencia da biblioteca](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), a outra caixa que vén e vai por si soa
- [Dialog](dialog.md) para unha mensaxe que agarda unha resposta
