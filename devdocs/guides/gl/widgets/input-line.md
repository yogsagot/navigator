<!-- source: c5da391243bf -->
# InputLine

Unha liña de texto editable cun cursor de texto: o `TInputLine` de Turbo Vision. Adoita estar nunha caixa de
diálogo, a miúdo dentro dun [Field](field.md), que engade un rótulo e un botón de historial.

![Unha liña de entrada nunha caixa de diálogo, que contén «readme.txt»](../../en/widgets/shots/input-line.svg)

## En marcado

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

`value` inicialízase, nunca se vincula: o widget asígnao en cada pulsación de tecla. Dea un texto inicial desde
Python (`dialog.new_name.value = "readme.txt"`) ou como argumento por palabra clave do construtor.

## En Python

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

Lea o texto de volta desde `accept()` ou despois de que responda a caixa de diálogo: `name.value`.

## Propiedades

| Propiedade | Por defecto | Que é |
|---|---|---|
| `value` | `""` | O texto. Inicialízase, nunca se vincula. |
| `max_length` | `0` | O texto máis longo que admite; `0` para ningún límite. |
| `password` | `False` | Mostra cada carácter como `*` e non copia nada del. |

## Teclas

| Tecla | Que fai |
|---|---|
| Left, Right, Home, End | Moven o cursor de texto; Ctrl+Left/Right por palabras; con Shift, seleccionan |
| Backspace, Delete | Borran un carácter, ou a selección |
| Ctrl+Insert, Ctrl+C | Copian a selección |
| Shift+Insert, Ctrl+V | Pegan |
| Down | Desprega o historial, cando a liña ten un |

Premer pon o cursor de texto baixo o punteiro do rato, arrastrar selecciona e un dobre clic selecciona unha palabra.

## Vexa tamén

- [`InputLine` na referencia da biblioteca](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Caixas de diálogo e controis](../09-dialogs-and-controls.md)
