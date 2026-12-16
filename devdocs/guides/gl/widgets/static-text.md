<!-- source: ca0c83f4b971 -->
# StaticText

Un bloque de texto que se axusta e nunca toma o teclado: o `TStaticText` de Turbo Vision. As palabras propias dunha
caixa de diálogo van nun. Un rótulo que pertence a un control e lle dá o foco é, no seu lugar, unha
[Label](label.md).

![Texto estático nunha caixa de diálogo: un parágrafo axustado e unha liña centrada](../../en/widgets/shots/static-text.svg)

## En marcado

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Say what the program is.
AboutDialog(Dialog):
    modal_width: 46
    modal_height: 12
    title: "About"
    buttons: "ok"

    StaticText:
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        wrap: True
        text: "A two-panel file manager for POSIX terminals, in the manner of DOS Navigator."

    StaticText:
        x: 2
        y: 6
        anchors:
            right: 2
        align: "center"
        links: True
        text: "https://github.com/yogsagot/navigator"
```

`StaticText` ten unha fila de alto se non di outra cousa: déalle unha `height` para o texto axustado.

## En Python

<!-- shot: 52x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="About", buttons="ok", modal_width=46, modal_height=12)
    StaticText(parent=dialog, x=2, y=2, width=42, height=3, wrap=True,
               text="A two-panel file manager for POSIX terminals, in the manner of DOS Navigator.")
    StaticText(parent=dialog, x=2, y=6, width=42, align="center", links=True,
               text="https://github.com/yogsagot/navigator")
    return dialog
```

Cambie o que di asignando `text`; repíntase.

## Propiedades

| Propiedade | Por defecto | Que é |
|---|---|---|
| `text` | `""` | O texto. Pode levar saltos de liña e un tramo `~A~`, pintado na cor de atallo. |
| `align` | `"left"` | `left`, `center` ou `right`, para cada liña por separado. |
| `wrap` | `False` | Pasa á seguinte unha liña máis longa que o widget; desactivado, a liña recórtase. |
| `links` | `False` | Escribe un enderezo `http://` ou `https://` do texto como unha hiperligazón que o terminal pode abrir. |

## Vexa tamén

- [`StaticText` na referencia da biblioteca](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Caixas de diálogo e controis](../09-dialogs-and-controls.md)
