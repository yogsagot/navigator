<!-- source: 3ba862d1356b -->
# HexLine

Os bytes do texto de outra linha como pares hexadecimais, editados em hexadecimal: o `THexLine` do DOS Navigator, que a caixa *Localizar* do visualizador põe sob *Buscar*. Ele mostra e edita o texto do [InputLine](input-line.md) que o seu `link` indica; digitar em qualquer um muda os dois.

![Uma caixa de diálogo com uma linha de texto e, abaixo dela, o mesmo texto como bytes hexadecimais](../../en/widgets/shots/hex-line.svg)

## Na marcação

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Search for text or bytes.
SearchDialog(Dialog):
    modal_width: 48
    modal_height: 11
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 6
        text: "~T~ext"
        link: text

    InputLine:
        id: text
        x: 9
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 6
        text: "~H~ex"
        link: bytes

    HexLine:
        id: bytes
        x: 9
        y: 4
        height: 1
        anchors:
            right: 2
        link: text
```

## Em Python

<!-- shot: 54x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Find", modal_width=48, modal_height=11)
    text = InputLine(parent=dialog, x=9, y=2, width=37, value="Navigator")
    hexes = HexLine(parent=dialog, x=9, y=4, width=37, height=1, link=text)
    Label(parent=dialog, x=2, y=2, width=6, text="~T~ext", link=text)
    Label(parent=dialog, x=2, y=4, width=6, text="~H~ex", link=hexes)
    return dialog
```

`data` guarda os bytes. Eles são o texto em `encoding`, mas uma edição hexadecimal pode produzir bytes que não são texto nessa codificação (`FF` em UTF-8): `data` os mantém, e a linha de texto mostra `U+FFFD` no que não se decodifica. Leia `data`, e não o texto, quando o que você quer são os bytes.

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `link` | `None` | O `InputLine` cujo texto este mostra; na marcação, um `id` do mesmo documento. |
| `encoding` | `"utf-8"` | O que o texto é em bytes. |
| `data` | `b""` | Os bytes, substituídos por inteiro a cada edição. |
| `cursor` | `0` | O byte em que está o cursor. |
| `low` | `False` | Se o cursor está no nibble baixo do byte. |

## Teclas

| Tecla | O que faz |
|---|---|
| `0`-`9`, `A`-`F` | Define o nibble alto, depois o baixo, depois avança; depois do fim, um byte `00` é acrescentado antes |
| Left, Right | Move um nibble |
| Backspace | Apaga o byte anterior (o que está sob o cursor, se no nibble baixo) |
| Delete | Apaga o byte sob o cursor |
| Up | O controle anterior, como Shift+Tab |

Qualquer outra tecla imprimível é engolida. Tab, Enter e Esc são da caixa de diálogo. Os dois cursores acompanham um ao outro, e a linha continua da esquerda para a direita numa tela espelhada.

## Veja também

- [`HexLine` na referência da biblioteca](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Caixas de diálogo e controles](../09-dialogs-and-controls.md)
