<!-- source: 2c764be8188a -->
# TabStrip

Uma fileira de abas, uma por documento, cada uma com sua própria marca de fechar: o que uma janela do editor mostra
acima do texto. Ao contrário de uma [TabView](tab-view.md), ela não tem páginas. Ela contém títulos e informa por
eventos o que o mouse pediu; a janela em que ela está alterna, fecha e reordena seus documentos.

![Uma janela com uma fileira de três abas, a segunda marcada como não salva](../../en/widgets/shots/tab-strip.svg)

## Na marcação

`items` é uma tupla de `TabItem`s, definida pelo Python; a marcação posiciona a faixa e trata seus eventos.

```nml
from navml.widgets.tab_strip import TabStrip
from navml.widgets.window import Window

#: Several documents, a tab each.
DocumentsWindow(Window):
    title: "Documents"

    TabStrip:
        id: tabs
        x: 1
        y: 1
        height: 1
        anchors:
            right: 1
```

```python
# documents_window.py
from navml.widgets.tab_strip import TabClosing, TabItem, TabMoved, TabSelected
from navml.widgets.window import Window


class DocumentsWindow(Window):
    def show(self, names: list[str]) -> None:
        self.tabs.items = tuple(TabItem(name) for name in names)
        self.tabs.current = 0

    async def on_tabs_tab_selected(self, event: TabSelected) -> bool:
        self.tabs.current = event.index         # the strip only asks; the window decides
        return True

    async def on_tabs_tab_closing(self, event: TabClosing) -> bool:
        items = list(self.tabs.items)
        del items[event.index]
        self.tabs.items = tuple(items)          # a new tuple: a changed one would not count
        self.tabs.current = min(self.tabs.current, len(items) - 1)
        return True

    async def on_tabs_tab_moved(self, event: TabMoved) -> bool:
        items = list(self.tabs.items)
        items.insert(event.new, items.pop(event.old))
        self.tabs.items = tuple(items)
        self.tabs.current = event.new
        return True
```

## Em Python

<!-- shot: 52x7 -->
```python
from navml.widgets.tab_strip import TabItem, TabStrip
from navml.widgets.window import Window


def example() -> Window:
    window = Window(x=1, y=0, width=50, height=6, title="Documents")
    strip = TabStrip(parent=window, x=1, y=1, width=48, height=1)
    strip.items = (
        TabItem("main.py"),
        TabItem("README.md", marked=True, tooltip="Not saved"),
        TabItem("setup.cfg"),
    )
    strip.current = 1
    return window
```

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `items` | `()` | As abas, da esquerda para a direita, como `TabItem`s. Substitua a tupla para alterá-la. |
| `current` | `-1` | O índice da aba atual; `-1` para nenhuma. |
| `first` | `0` | A primeira aba visível, para uma fileira longa demais para sua largura. |

Um `TabItem` é `caption`, `marked` (não salvo: um `☼` antes do nome) e `tooltip`.

Partes: `::tab` (`:selected` na atual), `::close`, `::mark`, `::arrow`.

| Método | O que faz |
|---|---|
| `reveal(index)` | Rola para que a aba *index* fique visível |
| `scroll(delta)` | Desloca a fileira *delta* abas |
| `tab_at(x)` | A aba sob a coluna *x* |

## Eventos

| Evento | Quando | Tratador |
|---|---|---|
| `TabSelected(index)` | Uma aba é pressionada | `on_tab_selected` |
| `TabClosing(index)` | Seu `×` é clicado | `on_tab_closing` |
| `TabMoved(old, new)` | Uma aba segura é arrastada além da metade de uma vizinha | `on_tab_moved` |

Um clique direito abre um menu com *Fechar*, *Fechar todas* e *Fechar as outras*, que pedem os comandos `CloseTab`,
`CloseAllTabs` e `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) da faixa para fora: a janela os trata. A roda e
as setas rolam uma fileira longa demais para a largura.

## Veja também

- [`TabStrip` na referência da biblioteca](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Eventos, comandos e teclas](../05-events-commands-keys.md)
