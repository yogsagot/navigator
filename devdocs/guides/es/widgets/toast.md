<!-- source: 4c2eabd8dc21 -->
# Toast

Un aviso pasajero: un pequeño cuadro con marco que dice que algo ha ocurrido, que ha terminado una copia en segundo
plano, y que desaparece solo al cabo de unos segundos o con un clic. Nunca toma el teclado ni espera respuesta; para
eso, use un [Dialog](dialog.md).

![Un toast titulado Copy que dice 12 files copied, abajo a la derecha de la pantalla](../../en/widgets/shots/toast.svg)

## En el marcado

Un toast se crea cuando algo ocurre, así que se muestra desde un manejador en lugar de declararse. Aun así, una
ventana puede darle un sitio propio:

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

`seconds: 0.0` mantiene un toast declarado para siempre. Uno que desapareciera solo se quitaría del árbol, y el
marcado no tendría nada que mostrar la vez siguiente.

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

Añádalo al widget sobre el que se muestra, normalmente la raíz: `app.root.add(toast)`. Su alto y su ancho se enlazan,
no se asignan, o la disposición de la raíz lo hace tan grande como la pantalla; enlace también `x` e `y` para
mantenerlo en una esquina al cambiar de tamaño. Cuenta sus `seconds` desde que se monta, y se quita a sí mismo cuando
pasan o cuando se hace clic en él; dé a `gone` un invocable para enterarse, por ejemplo para cerrar el hueco en una pila
de ellos:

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

`dismiss()` quita uno de inmediato.

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `text` | `""` | Lo que dice, en una línea. |
| `title` | `""` | En el borde superior, como el título de una ventana. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Cuánto tiempo se queda; `0.0` o menos para hasta que se haga clic. Un float: `seconds=0` se rechaza. |
| `natural_width` | calculado | El ancho que le gustaría tener: el texto con un espacio y el marco a cada lado, o el espacio del título. |
| `gone` | `None` | Se llama con el toast una vez que ha desaparecido. |

Su alto es de 3 filas. Un clic izquierdo sobre él lo descarta. Sus colores son los de la regla `Toast` de la hoja de
estilos, los del tooltip en los temas de Navigator.

## Véase también

- [`Toast` en la referencia de la biblioteca](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), el otro cuadro que aparece y desaparece solo
- [Dialog](dialog.md) para un mensaje que espera respuesta
