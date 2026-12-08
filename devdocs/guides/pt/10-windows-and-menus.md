<!-- source: 805c5d2b0d41 -->
# Janelas e menus

As janelas vivem numa [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop), sobrepostas, cada uma
delas uma [`Window`](../../reference/navml/widgets/window/window.md#window) que o usuário pode arrastar, redimensionar,
ampliar com zoom e fechar. Os menus são árvores de widgets de item invisíveis que uma
[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) ou um
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) mostra.

## Uma janela em marcação

```nml
from navml.commands import CloseWindow
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: A list of bookmarks, in a window of its own.
BookmarkWindow(Window):
    title: "Bookmarks"
    help_topic: "bookmarks.md"
    x = 10
    y = 3
    width = 40
    height = 15
    min_width: 24
    first_focus: list

    keys:
        escape: CloseWindow

    ListViewer:
        id: list
        framed: False
        anchors:
            fill: 1
```

- **O retângulo é estado.** Arrastar, redimensionar e dar zoom atribuem `x`, `y`, `width` e `height`; por isso dê a
  eles valores iniciais com `=`, nunca um vínculo.
- `first_focus` indica o controle que recebe o teclado sempre que a janela se torna ativa.
- `zoomable`, `resizable`, `closable` e `tileable` (todos ligados por padrão) desligam partes da moldura.
- `zoomed = True` abre a janela ocupando toda a área de trabalho.

## Abrir, trazer para a frente e fechar

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))

desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring notes forward with its keyboard
desktop.windows()              # bottom to top
desktop.window_numbered(1)     # notes: Win+1 / Alt+Shift+F1
notes.close()                  # off the desktop; the next one is activated
```

| Chamada | Faz |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | acrescenta por cima, numera, dá a ela o teclado |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | traz para a frente e devolve o teclado ao controle que o tinha |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | posiciona, mantendo-a na área de trabalho e acima do tamanho mínimo |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | ocupa a área de trabalho, ou volta |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: setas movem, Shift+setas redimensionam, Enter mantém, Esc desfaz |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *Janela > Lado a lado*, *Cascata*, *Fechar todas* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | fecha como o usuário pediu: pergunta antes, se a janela precisar |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | fecha agora, sem perguntas |

`Desktop.open_windows` é uma tupla reativa das janelas, substituída quando uma abre ou fecha; vincule-se a ela para
mostrar todas. *Janela > Lista* (Alt+0) é o comando `WindowManager`, que a área de trabalho executa; ele lista cada
janela por [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name), que uma janela pode
sobrescrever.

As teclas da própria área de trabalho: Ctrl+F5 tamanho/posição, Alt+Z zoom, F9/Shift+F9 próxima/anterior, Ctrl+F4
fechar, Alt+0 a lista.

## Perguntar antes de fechar

Uma janela que tem algo a perder diz isso em
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask), que é síncrono, e pergunta em
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), que pode mostrar um diálogo. O
ícone de fechar, Ctrl+F4, *Fechar todas* e sair do programa passam todos por eles.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import Desktop, Dialog, Window
from navigator.testing import FakeTerminal, Until, run_app


class Notes(Window):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.changed = True

    def must_ask(self) -> bool:
        return self.changed

    async def ask_to_close(self) -> bool:
        answer = await Dialog(
            title=self.title, prompt="Discard the changes?", buttons="yes-no"
        ).execute(self.application)
        return answer is True


root = Widget()
desktop = Desktop(parent=root)
desktop.fill_parent()
app = Application(root, terminal=FakeTerminal(80, 24))

notes = desktop.open(Notes(title="One", x=2, y=1, width=30, height=10))
other = desktop.open(Window(title="Two", x=10, y=4, width=30, height=10))
assert [w.number for w in desktop.windows()] == [1, 2]

desktop.tile()                       # one above the other
assert (notes.y, other.y) == (0, 12)

desktop.activate(notes)
run_app(app, [
    KeyEvent(key="f4", ctrl=True),   # Ctrl+F4: close the active window
    Until(lambda app: isinstance(app.modal, Dialog)),
    KeyEvent(key="enter"),           # Yes
    Until(lambda app: notes not in desktop.windows()),
])
assert desktop.active_window is other and other.number == 1
```

## A barra de menus em marcação

Os menus são escritos como uma árvore. `SubMenu` abre uma caixa, `MenuItem` pede um comando, `MenuLine` é um
separador. A forma em linha mantém cada item numa só linha:

```nml
from navml.commands import CascadeWindows, CloseWindow, NextWindow, TileWindows, WindowManager, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The application's menu.
MainMenu(MenuBar):
    SubMenu: text='~W~indow'
        id: window
        tooltip: "Arrange and switch windows"
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~T~ile', command=TileWindows
        MenuItem: text='C~a~scade', command=CascadeWindows
        SubMenu: text='~M~ore'
            id: window_more
            MenuItem: text='~L~ist...', command=WindowManager, key='Alt-0'
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
            tooltip: "Close the active window"
```

- Um item cujo comando nada pode executar no momento fica acinzentado; um item sem `command` fica sempre acinzentado.
- `key` só é mostrado enquanto nenhuma tabela de teclas vincula o comando; uma tecla vinculada é lida do atalho.
- `tooltip` aparece sobre o menu aberto; `help_topic` é o que F1 mostra enquanto o item está destacado.
- Um ✓ ao lado de um item é o `checks()` do comando (uma linha `checked:` num bloco `commands:`); `ticked: True` o
  marca de qualquer forma.
- Dê um `id` a todo submenu: é assim que o Python o encontra (`main_menu.window`).

## O menu próprio de uma janela

Um filho `SubMenu` de uma janela entra na barra enquanto essa janela está ativa, posicionado por `after`/`before`
(uma legenda da barra em inglês). `local_menu` faz desse mesmo menu o menu do clique direito e de Shift+F10:

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

GameWindow(Window):
    title: "Game"
    local_menu: game_menu

    SubMenu: text='~G~ame', after='File'
        id: game_menu
        tooltip: "This window's commands"
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

A barra mostra esses menus quando o seu
[`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) é a janela; o Navigator o vincula à
janela ativa da área de trabalho.

## Menus pelo Python

`MenuBar` e `SubMenu` compartilham os métodos de
[`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer). Uma âncora (`before=`,
`after=`, `remove_entry`) é um item, a legenda dele em inglês sem os tis, ou um comando.

<!-- test -->
```python
from navkit.commands import Command
from navml.widgets import MenuBar


class Greet(Command):
    title = "Greet"


bar = MenuBar()
file = bar.add_submenu("~F~ile")
file.add_item("~O~pen", key="F3")
file.add_line()
file.add_item("~Q~uit")
file.add_item("~G~reet", Greet, before="Quit")

assert [getattr(e, "text", "---") for e in file.entries()] == ["~O~pen", "---", "~G~reet", "~Q~uit"]
assert bar.item_for(Greet).text == "~G~reet"
assert [e.text for e in bar.path_to(Greet)] == ["~F~ile", "~G~reet"]

file.entry("Open").disabled = True    # greyed whatever its command says
file.entry("Quit").hidden = True      # left out of the box
file.move_entry(Greet, after="Open")
file.remove_entry(Greet)
```

## Menus pop-up

Um [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) mostra um `SubMenu` em
qualquer lugar e responde o `MenuItem` escolhido, ou `None`. Como um diálogo, ele é iniciado com `spawn` e aguardado
ali.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import PopupMenu, SubMenu
from navigator.testing import FakeTerminal, Until, run_app

sort = SubMenu()
for caption in ("By ~n~ame", "By ~s~ize", "By ~d~ate"):
    sort.add_item(caption)       # no command: a choice, never greyed

chosen = []


async def pick(app: Application) -> None:
    item = await PopupMenu(sort, 5, 2, title="Sort").execute(app)
    chosen.append(item.text if item is not None else None)


app = Application(Widget(), terminal=FakeTerminal(60, 16))
run_app(app, [
    lambda app: app.spawn(pick(app)),
    KeyEvent(key="s", char="s"),
    Until(lambda app: chosen),
])
assert chosen == ["By ~s~ize"]
```

## Menus de contexto

Um clique direito, a tecla Menu ou Shift+F10 abre o menu de contexto de um widget. Uma janela recebe um de
`local_menu`. Qualquer outro widget mistura
[`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) e contém um filho
[`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), que nunca entra na barra:

```python
from navml.widgets import ContextMenu, ContextMenuHost, ListViewer
from navml.widgets.dialog.commands import ClipboardCopy


class FileList(ContextMenuHost, ListViewer):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        menu = ContextMenu(parent=self)
        menu.add_item("~C~opy", ClipboardCopy)

    def prepare_context(self, x: int, y: int) -> None:
        index = self.index_at(x, y)          # move to the row clicked first
        if index is not None:
            self.cursor = index
```

O comando escolhido é executado a partir do host, não do que estava com o teclado. Sobrescreva
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) para
montar um menu que dependa do que está sob o ponteiro.

## A paleta de comandos

Alt+Shift+P abre a *Paleta de comandos* do Navigator: todo `MenuItem` com um comando, habilitado ou acinzentado, a
partir de onde estava o teclado, mais todo comando com título que uma tabela de teclas vincula ali. Um comando novo não
precisa de nada a mais para aparecer: um item de menu ou um atalho de teclado com um `title` basta.
