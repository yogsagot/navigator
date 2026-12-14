<!-- source: 1c0cf3dcafd1 -->
# Desktop

A camada onde as janelas vivem: o `TDeskTop` do Turbo Vision, sem o fundo. Ela guarda a ordem das janelas (a de cima
tem o teclado), numera-as de 1 a 9 e executa os comandos de janela: zoom, próxima, fechar, lado a lado, cascata, a
lista. Uma área de trabalho não desenha nada por si mesma, então o que estiver atrás dela aparece entre as janelas;
aqui é o padrão de fundo da área de trabalho do DOS Navigator.

![Duas janelas sobrepostas numa área de trabalho, a segunda por cima e ativa](../../en/widgets/shots/desktop.svg)

## Na marcação

Janelas declaradas como filhas de uma área de trabalho estão nela desde o início, numeradas em ordem; a última fica
por cima. Seus retângulos são estado que o usuário altera, então são dados com `=`, nunca vinculados.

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

Ponha a área de trabalho onde as janelas podem ficar, normalmente preenchendo a faixa entre uma barra de menu e uma
barra de teclas; seu tamanho é vinculado por quem a posiciona, e cada janela é puxada de volta para dentro dela quando
ela encolhe.

## Em Python

`open()` acrescenta uma janela por cima, numera-a e lhe dá o teclado:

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

Depois, com a aplicação em execução:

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

## Propriedades e métodos

| Nome | O que é |
|---|---|
| `active_window` | A janela de cima, que tem o teclado; `None` numa área de trabalho vazia. Reativa. |
| `open_windows` | As janelas na ordem em que vieram, uma tupla substituída quando uma abre ou fecha. Reativa: vincule-se a ela para listá-las. |
| `open(window)` | Põe uma janela por cima, numera-a e lhe dá o teclado. |
| `activate(window)` | Traz uma janela para a frente e lhe devolve o controle que teve o teclado por último. |
| `close_window(window)` | Retira uma janela; a próxima é ativada e os números se ajustam. |
| `windows()` | As janelas, de baixo para cima. |
| `window_numbered(n)` | A janela de número *n*, se houver. |
| `next_window()`, `previous_window()` | Ativam a janela seguinte ou a anterior. |
| `tile()`, `cascade()`, `close_all()` | *Janela > Lado a lado*, *Cascata* e *Fechar todas* do DOS Navigator. |

## Eventos e teclas

| Evento | Quando |
|---|---|
| `OpenedEvent` | Uma janela foi aberta com a aplicação em execução. |
| `EmptiedEvent` | A última janela foi fechada. |

| Tecla | O que faz |
|---|---|
| Ctrl+F5 | Redimensiona ou move a janela ativa |
| Alt+Z | Zoom da janela ativa |
| F9, Shift+F9 | A janela seguinte ou a anterior |
| Ctrl+F4 | Fecha a janela ativa |
| Alt+0, Win+0 | A lista de janelas |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | A janela com esse número |

As teclas chegam à área de trabalho depois dos filhos da própria janela ativa, então uma janela pode ficar com uma
delas para si.

## Veja também

- [`Desktop` na referência da biblioteca](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Janelas e menus](../10-windows-and-menus.md)
