<!-- source: c5da391243bf -->
# InputLine

Uma linha de texto editável com um cursor de texto: o `TInputLine` do Turbo Vision. Normalmente ela fica numa caixa
de diálogo, muitas vezes dentro de um [Field](field.md), que acrescenta um título e um botão de histórico.

![Uma linha de entrada numa caixa de diálogo, contendo "readme.txt"](../../en/widgets/shots/input-line.svg)

## Na marcação

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a new name.
RenameDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Rename"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~N~ew name"
        link: new_name

    InputLine:
        id: new_name
        x: 13
        y: 2
        anchors:
            right: 2
        max_length: 255
```

`value` recebe um valor inicial, nunca um vínculo: o widget o atribui a cada tecla digitada. Dê um texto inicial pelo
Python (`dialog.new_name.value = "readme.txt"`) ou como argumento nomeado do construtor.

## Em Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Rename", modal_width=40, modal_height=8)
    name = InputLine(parent=dialog, x=13, y=2, width=25, value="readme.txt", max_length=255)
    Label(parent=dialog, x=2, y=2, width=10, text="~N~ew name", link=name)
    return dialog
```

Leia o texto de volta em `accept()` ou depois que o diálogo responder: `name.value`.

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `value` | `""` | O texto. Recebe um valor inicial, nunca um vínculo. |
| `max_length` | `0` | O texto mais longo que ela aceita; `0` para sem limite. |
| `password` | `False` | Mostra cada caractere como `*` e não copia nada dele. |

## Teclas

| Tecla | O que faz |
|---|---|
| Left, Right, Home, End | Movem o cursor de texto; Ctrl+Left/Right por palavras; com Shift, selecionam |
| Backspace, Delete | Apagam um caractere, ou a seleção |
| Ctrl+Insert, Ctrl+C | Copiam a seleção |
| Shift+Insert, Ctrl+V | Colam |
| Down | Abre o histórico, quando a linha tem um |

Pressionar o botão do mouse põe o cursor de texto sob o ponteiro, arrastar seleciona e um clique duplo seleciona uma
palavra.

## Veja também

- [`InputLine` na referência da biblioteca](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Caixas de diálogo e controles](../09-dialogs-and-controls.md)
