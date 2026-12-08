<!-- source: 6222934c4d1d -->
# Valores reativos

Um atributo reativo parece um atributo comum, mas lembra quem o leu. Altere-o, e tudo o que deriva dele fica
desatualizado; os widgets que o desenharam se redesenham. Tudo isso fica em
[`navkit.reactive`](../../reference/navkit/reactive.md).

| Declaração | O que é |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | uma fonte: um valor que você atribui |
| [`computed`](../../reference/navkit/reactive.md#computed) | um valor derivado de outros, recalculado quando lido depois que eles mudam |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | um atributo reativo de *uma instância* que segue uma expressão |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | um efeito colateral executado de novo depois que suas entradas mudam |

## `reactive` e `computed`

<!-- test -->
```python
from navkit.reactive import computed, reactive


class Selection:
    names: tuple[str, ...] = reactive(())
    cursor: int = reactive(0)

    @computed
    def current(self) -> str | None:
        return self.names[self.cursor] if self.names else None


selection = Selection()
selection.names = ("a.txt", "b.txt")
selection.cursor = 1
assert selection.current == "b.txt"  # recomputed on read, once
```

Qualquer objeto com `__dict__` pode tê-los; em um [`Widget`](../../reference/navkit/widget.md#widget), a mudança de
qualquer atributo reativo pede um redesenho. Dê um valor padrão mutável com `factory=`:
`entries: list = reactive(factory=list)`.

**Uma escrita é verificada contra a anotação.** `count: int = reactive(0)` recusa um `str` com
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (um `TypeError`). Anote como `Any`, ou não
anote, para pular a verificação.

## Coleções precisam ser substituídas

Uma mudança é notada quando o atributo recebe um valor *diferente*. Alterar uma lista no lugar e atribuí-la de volta
não muda nada.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Um valor computado não pode escrever

Um valor computado é puro: ele pode ser executado de novo a qualquer momento, até no meio de um desenho. Atribuir um
atributo reativo a partir dele lança [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror). Use um
efeito para isso.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Vínculos

`obj.attr = bind(lambda obj: ...)` faz o atributo de uma instância seguir uma expressão. A expressão recebe o objeto
dono do atributo; ela é executada de forma preguiçosa e só de novo quando algo que ela leu mudou. É nisso que as
expressões de propriedade da marcação são compiladas.

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, reactive, unbind
from navkit.widget import Widget

parent = Widget(width=80, height=25)
child = parent.add(Widget())
child.width = bind(lambda w: w.parent.width // 2)
assert child.width == 40
parent.width = 100
assert child.width == 50

try:
    child.width = 10  # assigning over a live binding raises
except ReactiveError:
    pass

unbind(child, Widget.width)  # keeps the last value; now assignable again
child.width = 10
assert not is_bound(child, Widget.width)
```

- **Atribuir um valor sobre um vínculo ativo lança uma exceção.** Chame `unbind()` antes, ou atribua outro `bind()`
  para substituí-lo.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  e [`peek()`](../../reference/navkit/reactive.md#peek) indicam o atributo pelo atributo de classe (`Widget.width`),
  não por uma string.
- `bind()` em um atributo que não é reativo é simplesmente guardado: nada segue a expressão. O repr dele,
  `<unassigned binding ...>`, denuncia isso.
- Uma propriedade de widget pela qual o próprio widget navega, como o `path` de um painel, não pode ser vinculada:
  ela é atribuída conforme o usuário se move. Dê a ela um valor inicial.

## Efeitos

Um efeito roda uma vez imediatamente (é assim que ele descobre o que lê) e de novo depois que qualquer um desses
valores muda. Ele roda **depois do lote de eventos, antes do desenho**, nunca no meio de um tratador. Ele pode
atribuir, ler o disco por meio de uma thread, ou qualquer outra coisa.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Viewer(Widget):
    path: str = reactive("")
    title: str = reactive("")

    def mounted(self):
        # In mounted(), not __init__: remove() disposes a widget's effects.
        effect(self, Viewer._retitle)

    def _retitle(self):
        self.title = f"View: {self.path or 'nothing'}"

    async def on_key(self, event):
        self.path = "/etc/hosts"
        return True


viewer = Viewer()
run_app(Application(viewer, terminal=FakeTerminal()), [KeyEvent("enter")])
assert viewer.title == "View: /etc/hosts"
```

**Os efeitos ficam em `mounted()`** em qualquer widget que possa ser removido e recolocado:
[`remove()`](../../reference/navkit/widget.md#widgetremove) descarta os efeitos de toda a subárvore, e um widget
recolocado é montado de novo. `effect()` retorna um handle cujo `dispose()` o interrompe antes.

Use [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) para ler um valor dentro de um efeito sem
depender dele, tipicamente o atributo que o efeito está prestes a atribuir.

## Testes sem uma aplicação

Sem um loop rodando, nada executa os efeitos enfileirados. Um teste que altera um modelo diretamente chama
[`settle()`](../../reference/navigator/testing.md#settle) antes de verificar.

<!-- test -->
```python
from navkit.reactive import effect, reactive
from navigator.testing import settle


class Model:
    query: str = reactive("")


model = Model()
searches = []
effect(model, lambda m: searches.append(m.query))
model.query = "*.py"
assert searches == [""]  # queued, not run
settle()
assert searches == ["", "*.py"]
```
