<!-- source: ca0c83f4b971 -->
# StaticText

Um bloco de texto que quebra linhas e nunca recebe o teclado: o `TStaticText` do Turbo Vision. As palavras do próprio
diálogo vão num deles. Um rótulo que pertence a um controle e lhe dá o foco é, em vez disso, um [Label](label.md).

![Texto estático num diálogo: um parágrafo com quebra de linha e uma linha centralizada](../../en/widgets/shots/static-text.svg)

## Na marcação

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

`StaticText` tem uma linha de altura, a menos que diga outra coisa: dê-lhe uma `height` para texto com quebra de
linha.

## Em Python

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

Mude o que ele diz atribuindo `text`; ele é redesenhado.

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `text` | `""` | O texto. Pode conter quebras de linha e um trecho `~A~`, desenhado na cor de atalho. |
| `align` | `"left"` | `left`, `center` ou `right`, para cada linha separadamente. |
| `wrap` | `False` | Quebra uma linha mais longa que o widget para a seguinte; desligado, a linha é cortada. |
| `links` | `False` | Escreve um endereço `http://` ou `https://` do texto como um hiperlink que o terminal pode abrir. |

## Veja também

- [`StaticText` na referência da biblioteca](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Caixas de diálogo e controles](../09-dialogs-and-controls.md)
