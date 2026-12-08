<!-- source: 80b88576cd08 -->
# Widgets

Um [`Widget`](../../reference/navkit/widget.md#widget) é um retângulo em uma árvore. Ele desenha as próprias células,
pode receber o teclado e recebe os eventos de mouse dirigidos a ele. Tudo o que está na tela, da moldura de uma linha
de painel à área de trabalho inteira, é um widget.

## Geometria

`x`, `y`, `width` e `height` são reativos e **relativos ao pai**. A raiz fica na origem da tela.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

A aplicação chama [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) na raiz a cada
redimensionamento. Por padrão, um widget ocupa a área inteira e a repassa aos filhos, sem mexer em nenhum lado que
tenha um vínculo. Por isso **um widget posicionado a partir do Python vincula seus lados** em vez de atribuí-los, ou
o primeiro layout o deixa do tamanho do pai:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) e
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) são atalhos para [vínculos](04-reactive.md); qualquer
outra forma é um `bind()` seu:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

Na marcação, a geometria é escrita como propriedades e `anchors:`, e toda ela é vinculada.

## Desenho

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) desenha o widget, mas não seus filhos. A
[`Surface`](../../reference/navkit/screen.md#surface) cobre exatamente o widget, então desenhe a partir de `0, 0`; nada
fora dele pode ser alcançado.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) preenche um retângulo.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) desenha uma string e
  retorna as células usadas.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) desenha uma string em vários
  estilos, dados como pares `(text, style)`.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) desenha uma
  moldura.

**Desenhe texto com `draw_text`/`draw_runs`, nunca uma célula de cada vez.** Eles fazem o layout de hebraico e árabe,
de caracteres largos e de marcas combinantes, e espelham em uma tela da direita para a esquerda. Uma legenda com uma
letra destacada é uma única chamada a `draw_runs`:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

As cores vêm da folha de estilos: `self.style` para o widget, `self.part_style("row", selected=True)` para uma parte
nomeada que ele desenha (veja [Folhas de estilos](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) desenha por cima dos filhos, para uma
decoração que precisa ficar no topo.

## A árvore

[`add(child)`](../../reference/navkit/widget.md#widgetadd) acrescenta o filho e o retorna; o último filho fica por
cima. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) o desliga, junto com tudo o que está abaixo
dele. `parent` e `children` são o que o nome diz.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Um filho também pode receber o pai no construtor: `Label(parent=dialog)`.

## Ciclo de vida: `mounted()` e `unmounting()`

Um widget está *montado* enquanto está na árvore de uma aplicação
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) é chamado quando ele entra (os pais primeiro);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting), logo antes de ele sair (os filhos primeiro).
Ambos são métodos síncronos comuns.

```python
class Clock(Widget):
    def mounted(self):
        # The application, the stylesheet and the size are all there now.
        self._timer = self.application.call_every(1, self._tick)

    def unmounting(self):
        # Release what the reactive layer does not own: timers, processes, files.
        self._timer.cancel()

    async def _tick(self):
        self.invalidate()
```

Os efeitos também são criados em `mounted()`; `remove()` os descarta (veja [Valores reativos](04-reactive.md)).

## Foco

As teclas vão para [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Um widget que
as quer define `can_focus = True` e toma o teclado com [`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) avança na ordem de tabulação (widgets visíveis
e focáveis, na ordem da árvore).

Uma tecla vai primeiro para o widget em foco e depois para cada um de seus ancestrais, até que um tratador retorne
`True`. Sem nada em foco, ela só chega à raiz.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

Defina `can_focus` em `__init__` ou na marcação, nunca como um atributo de classe comum: isso esconderia o reativo.

## Teclas e o mouse

`on_key` recebe um [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` é a tecla inteira
(`"ctrl+shift+f6"`), `matches()` compara com especificações, `char` é o texto digitado, `is_printable` diz se ele deve
ser inserido.

```python
async def on_key(self, event):
    if event.matches("ctrl+y"):
        self.delete_line()
    elif event.is_printable:
        self.insert(event.char)
    else:
        return False  # not ours: let the ancestors have it
    return True
```

`on_mouse_click` recebe um [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) nas **coordenadas do
próprio widget**. Ele recebe todo relato do mouse, movimentos e roda incluídos, então verifique `action` e `button`.
Um clique duplo chega como um `DoubleClickEvent` (`on_double_click`) depois do seu pressionamento; uma colagem, como
um `PasteEvent` (`on_paste`), oferecido ao caminho do foco como uma tecla.

```python
async def on_mouse_click(self, event):
    if event.button == "left" and event.action == "press":
        self.cursor = event.y
        return True
    if event.is_wheel:
        self.scroll(-3 if event.button == "wheel_up" else 3)
        return True
    return False
```

Teclas vinculadas a comandos são uma ferramenta melhor do que um `on_key` comprido; veja
[Eventos, comandos e teclas](05-events-commands-keys.md).

## Widgets modais e sobreposições

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) acrescenta um widget como último
filho da raiz, por cima de tudo. Um widget com `modal = True` toma toda a entrada enquanto está montado: o foco fica
dentro dele, cliques fora dele não chegam a nada, e a tabela de teclas da própria aplicação fica de lado. Removê-lo
devolve o foco.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Popup(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.modal = True
        self.can_focus = True

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, fill=" ")
        surface.draw_text(2, 1, "Esc closes", self.style)

    async def on_key(self, event):
        if event.matches("escape"):
            self.parent.remove(self)
        return True  # a modal keeps every key


class Screen(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.seen = []

    async def on_key(self, event):
        self.seen.append(event.name)
        if event.matches("f2"):
            popup = Popup()
            popup.pin_rect(5, 2, 20, 3)  # bound, or it would fill the screen
            self.application.overlay(popup)
        return True


screen = Screen()
app = Application(screen, terminal=FakeTerminal(40, 10))
screen.focus()
modals = []
run_app(app, [
    KeyEvent("f2"),
    lambda app: modals.append(app.modal),
    KeyEvent("a", "a"),          # goes to the popup, not to the screen
    KeyEvent("escape"),
    KeyEvent("b", "b"),          # back to the screen
])
assert isinstance(modals[0], Popup)
assert screen.seen == ["f2", "b"]
assert app.focused is screen and app.modal is None
```

Diálogos, janelas e menus são construídos sobre isso; o `Dialog.execute()` do navml se sobrepõe e responde quando se
fecha ([Diálogos e controles](09-dialogs-and-controls.md)). A geometria de um diálogo precisa ser vinculada pelo mesmo
motivo que a do popup aqui.

## O cursor

O cursor do terminal só é mostrado onde um widget no caminho do foco o pede.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) retorna `(x, y)` nas coordenadas do
próprio widget, ou `None`. Seu formato é a propriedade de estilo [`caret`](../../reference/navkit/widget.md#widgetcaret).

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Line(Widget):
    text: str = reactive("")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface):
        surface.fill(0, 0, self.width, 1, " ", self.style)
        surface.draw_text(0, 0, self.text, self.style)

    def cursor_position(self):
        return (len(self.text), 0)

    async def on_key(self, event):
        if event.is_printable:
            self.text += event.char
            return True
        if event.matches("backspace"):
            self.text = self.text[:-1]
            return True
        return False


line = Line()
app = Application(line, terminal=FakeTerminal(20, 1))
line.focus()
run_app(app, [KeyEvent("h", "h"), KeyEvent("i", "i"), KeyEvent("x", "x"), KeyEvent("backspace")])
assert line.text == "hi"
assert line.cursor_position() == (2, 0)
```
