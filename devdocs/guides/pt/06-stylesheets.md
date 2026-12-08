<!-- source: 315cf2589486 -->
# Folhas de estilos

As cores nunca são escritas no código. Um widget desenha com `self.style` ou `self.part_style(...)`, e uma folha de
estilos `.nss` diz o que eles são. A linguagem tem a forma do CSS: seletores, chaves, uma cascata por especificidade.

## Uma folha

```nss
/* Variables first; a theme redefines them. */
$surface: blue;
$accent: light_cyan;

Panel { fg: $accent; bg: $surface }
Panel:focused { bold: true }
Panel::row:selected { fg: black; bg: cyan }
Panel:active::row:selected { bg: light_cyan }
Dialog Button.default { fg: white }
#clock { fg: yellow; bg: black }
MenuBar, KeyBar { fg: black; bg: cyan }
```

As declarações são os campos de [`Style`](../../reference/navkit/style.md#style) -- `fg`, `bg`, `bold`, `dim`,
`italic`, `underline`, `reverse`, `strike` -- ou uma propriedade que um widget declara (abaixo). Os valores são
literais:

| Tipo | Grafia |
|---|---|
| cor com nome | `black` ... `light_gray`, `dark_gray` ... `white` (os dezesseis nomes do VGA) |
| índice da paleta | `0` a `255` |
| cor verdadeira (true color) | `#0088ff`, `rgb(0, 136, 255)` |
| a do próprio terminal | `default` (em `fg` e `bg`) |
| sinalizador | `true`, `false` |
| variável | `$name` |

Uma propriedade desconhecida, um valor ilegível ou uma variável não definida é um erro que indica a linha.

## Seletores

| Seletor | Corresponde a |
|---|---|
| `Panel` | um widget cuja classe, ou uma classe base, se chama `Panel` |
| `.default` | um widget com essa classe em `classes` |
| `:focused` | um widget cujo atributo com esse nome é verdadeiro (`focused`, `focus_within`, `hovered`, `inert` ou qualquer atributo reativo seu) |
| `:not(.hidden)` | a negação de um seletor composto |
| `#clock` | um widget cujo `name` é `clock` |
| `Panel::row` | uma *parte* que o widget desenha, não um widget |
| `Dialog Button`, `Dialog > Button` | descendente, filho |

A especificidade é a do CSS: nomes, depois classes e estados, depois tipos. Um empate vai para a regra carregada por
último. Não existe `!important`.

`#name` corresponde ao [`Widget.name`](../../reference/navkit/widget.md#widgetname) reativo, não a um `id` da marcação.
Um widget que uma regra nomeia precisa de `name: "clock"` na sua marcação.

## A cascata

O [`style`](../../reference/navkit/widget.md#widgetstyle) de um widget é computado nesta ordem:

1. o estilo do pai (todo campo de `Style` é herdado),
2. as regras que correspondem,
3. o próprio [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) do widget.

Um widget sobre o qual a folha nada diz fica com a aparência do seu contêiner. Não se pode atribuir a `style`; mude o
estilo de um único widget pelo seu estilo inline, ou marcando-o com uma classe:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Só os atributos reativos mudam o estilo: um `:state` que lê um atributo comum corresponde uma vez e nunca mais.

## Partes

O que um widget desenha e não é um widget próprio -- as linhas de uma lista, o título de uma moldura -- é uma parte.
O widget declara as suas partes e passa os estados delas quando desenha.

<!-- test -->
```python
from navkit.application import Application
from navkit.reactive import reactive
from navkit.style import BLUE, CYAN, WHITE, YELLOW
from navkit.stylesheet import parse
from navkit.widget import Widget


class Names(Widget):
    parts = ("row",)
    items: tuple[str, ...] = reactive(())
    cursor: int = reactive(0)

    def render(self, surface):
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        for y, name in enumerate(self.items[: self.height]):
            style = self.part_style("row", selected=y == self.cursor, classes=[name.rsplit(".", 1)[-1]])
            surface.draw_text(0, y, name.ljust(self.width), style, self.width)


sheet = parse("""
Names { fg: white; bg: blue }
Names::row.py { fg: yellow }
Names::row:selected { bg: cyan }
""")
names = Names(width=20, height=5)
Application(names, stylesheet=sheet)  # attaching it to an application gives it the sheet
names.items = ("setup.py", "README.md")

assert names.style.fg == WHITE and names.style.bg == BLUE
assert names.part_style("row", selected=True, classes=["py"]).bg == CYAN
assert names.part_style("row", classes=["py"]).fg == YELLOW
```

- `part_style(part, *, classes=(), **states)` recebe as classes e os estados da parte; só os estados verdadeiros
  contam.
- Uma parte herda do estilo do próprio widget; um estado ou uma classe do próprio widget podem restringir uma parte:
  `Panel:active::row`, `EditWindow.modified::title`.
- Um nome de parte que o widget não lista em `parts` lança uma exceção no primeiro desenho.
- Resolva uma parte uma vez por linha ou por quadro, não por célula.

## Propriedades de estilo

Uma configuração que não é uma cor -- uma borda, um conjunto de caracteres -- é uma
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) declarada no widget que a lê. O valor padrão dá
o tipo; `values` limita uma palavra-chave a um vocabulário. Essas propriedades não são herdadas.

<!-- test -->
```python
from navkit.application import Application
from navkit.stylesheet import StyleProperty, parse
from navkit.widget import Widget


class Meter(Widget):
    meter_marks = StyleProperty("blocks", values=("blocks", "hashes"))

    def render(self, surface):
        mark = "#" if self.meter_marks == "hashes" else "█"
        surface.draw_text(0, 0, mark * 5, self.style)


meter = Meter(name="cpu")
Application(meter, stylesheet=parse("#cpu { meter_marks: hashes }"))
assert meter.meter_marks == "hashes"

other = Meter()
other.merge_style("meter_marks: blocks")
assert other.meter_marks == "blocks"
```

Ler uma propriedade de estilo dá a resposta da cascata; atribuir a uma lança uma exceção. Uma folha que nomeia uma
propriedade que nenhum widget importado declara é recusada, então **uma folha é analisada depois que os widgets que
ela estiliza são importados**. `Widget.border` (`single`, `double`, ...) e `Widget.caret` (a forma do cursor) são
declaradas em todo widget.

## Na marcação

O bloco `style:` de um componente é o seu estilo inline, na própria gramática de valores da folha, variáveis
incluídas:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Carregando folhas e temas

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) lê uma folha;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) e [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
combinam várias em ordem. As variáveis de todas elas são combinadas primeiro, e as posteriores vencem, de modo que um
tema é uma folha de definições de variáveis carregada depois das regras.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Um widget pode trazer a sua própria folha em [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet), que
então governa ele e a sua subárvore no lugar da folha da aplicação.

As regras do Navigator são `navigator/styles/navigator.nss` (com `attributes.nss`); cada tema em
`navigator/styles/themes/` define as variáveis. `load_scheme(theme)` em `navigator/lib/appearance/scheme.py`
importa os widgets e as lê em ordem:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` escolhe um na inicialização e `--list-themes` lista os nomes; as paletas do usuário de
*Opções > Cores* e os temas armazenados ficam ao lado de `navigator.ini`.
