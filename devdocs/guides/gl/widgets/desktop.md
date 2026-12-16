<!-- source: 1c0cf3dcafd1 -->
# Desktop

A capa na que viven as xanelas: o `TDeskTop` de Turbo Vision, sen o seu fondo. Garda a orde das xanelas (a de arriba
ten o teclado), numéraas do 1 ao 9 e executa as ordes de xanela: ampliar, seguinte, pechar, mosaico, fervenza, a
lista. Un escritorio non pinta nada por si mesmo, así que entre as xanelas vese o que haxa detrás; aquí iso é o
patrón de escritorio de DOS Navigator.

![Dúas xanelas superpostas nun escritorio, a segunda enriba e activa](../../en/widgets/shots/desktop.svg)

## En marcado

As xanelas declaradas como fillas dun escritorio están nel desde o principio, numeradas en orde; a última queda
enriba. Os seus rectángulos son estado que cambia o usuario, así que se dan con `=`, nunca vinculados.

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: Two windows to start with.
Workspace(Desktop):
    Window:
        id: folders
        title: "Folders"
        x = 2
        y = 1
        width = 26
        height = 9

        ListViewer:
            items: ["bin", "docs", "src", "tests"]
            framed: False
            anchors:
                fill: 1

    Window:
        id: notes
        title: "Notes"
        x = 18
        y = 4
        width = 34
        height = 10

        ListViewer:
            items: ["Release on Friday", "Answer the mail", "Back up /srv"]
            framed: False
            anchors:
                fill: 1
```

Coloque o escritorio onde poden ir as xanelas, normalmente enchendo a franxa entre unha barra de menú e unha barra de
teclas; o seu tamaño vincúlao quen o coloca, e cada xanela devólvese a el cando se encolle.

## En Python

`open()` engade unha xanela enriba, numéraa e dálle o teclado:

<!-- shot: 56x16 -->
```python
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Desktop:
    desktop = Desktop(width=56, height=16)
    for title, x, y, items in (("Folders", 2, 1, ["bin", "docs", "src", "tests"]),
                               ("Notes", 18, 4, ["Release on Friday", "Answer the mail", "Back up /srv"])):
        window = Window(title=title, x=x, y=y, width=34 if title == "Notes" else 26, height=10)
        lines = ListViewer(parent=window, items=items, framed=False)
        lines.pin_edges(left=1, top=1, right=1, bottom=1)
        desktop.open(window)
    return desktop
```

Despois, coa aplicación en execución:

```python
from navml.widgets.desktop import Desktop
from navml.widgets.window import Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))
desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring it forward, with the control that had its keyboard
desktop.window_numbered(1)     # notes: Win+1, or Alt+Shift+F1
desktop.tile()                 # Window > Tile; also cascade() and close_all()
```

## Propiedades e métodos

| Nome | Que é |
|---|---|
| `active_window` | A xanela de arriba, que ten o teclado; `None` nun escritorio baleiro. Reactiva. |
| `open_windows` | As xanelas na orde en que chegaron, unha tupla que se substitúe cando se abre ou se pecha unha. Reactiva: vincúlese a ela para listalas. |
| `open(window)` | Pon unha xanela enriba, numéraa e dálle o teclado. |
| `activate(window)` | Ergue unha xanela e devólvelle o control que tivo o seu teclado por última vez. |
| `close_window(window)` | Retira unha xanela; actívase a seguinte e os números péchanse. |
| `windows()` | As xanelas, de abaixo arriba. |
| `window_numbered(n)` | A xanela co número *n*, se a hai. |
| `next_window()`, `previous_window()` | Activa a xanela seguinte ou a anterior. |
| `tile()`, `cascade()`, `close_all()` | *Xanela > Mosaico*, *Fervenza* e *Pechar todo* de DOS Navigator. |

## Eventos e teclas

| Evento | Cando |
|---|---|
| `OpenedEvent` | Abriuse unha xanela mentres se executa a aplicación. |
| `EmptiedEvent` | Pechouse a última xanela. |

| Tecla | Que fai |
|---|---|
| Ctrl+F5 | Cambiar o tamaño da xanela activa ou movela |
| Alt+Z | Ampliar a xanela activa |
| F9, Shift+F9 | A xanela seguinte ou a anterior |
| Ctrl+F4 | Pechar a xanela activa |
| Alt+0, Win+0 | A lista de xanelas |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | A xanela con ese número |

As teclas chegan ao escritorio despois dos propios fillos da xanela activa, así que unha xanela pode quedar cunha para
si.

## Vexa tamén

- [`Desktop` na referencia da biblioteca](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Xanelas e menús](../10-windows-and-menus.md)
