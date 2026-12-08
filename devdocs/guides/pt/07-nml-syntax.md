<!-- source: a4f4642c6a46 -->
# A linguagem `.nml`

Um documento `.nml` declara uma classe de widget: as suas propriedades, os seus filhos e como eles são posicionados,
e reações de uma linha a eventos. O build o transforma em Python (veja [Componentes](08-components.md)). A sintaxe é
baseada em indentação, como a do Kivy; o modelo é o do QML: uma árvore de widgets cujos valores de propriedade são
expressões que se mantêm atualizadas.

## Um documento inteiro

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Ask for a file's new name.
RenameDialog(Dialog):
    #: The name before the rename.
    property old_name: ""

    modal_width: 52
    modal_height: 10
    title: "Rename"

    Field:
        id: entry
        y: 2
        anchors:
            left: 2
            right: 14
        label_text: "~N~ew name"
        label_width: 10

    Button:
        id: browse
        y: 2
        width: 11
        height: 2
        anchors:
            right: 2
        text: "~B~rowse"

    CheckBoxes:
        id: options
        y: 4
        height: 1
        anchors:
            left: 2
            right: 2
        items: ["~K~eep the extension"]
        visible: "." in root.old_name
```

De cima para baixo: importações Python, um comentário de documentação `#:`, o bloco raiz que nomeia a classe e a sua
base, uma propriedade declarada, três linhas que definem propriedades que a base declara e, por fim, três filhos,
cada um num bloco próprio.

## Regras léxicas

- Os blocos são formados por indentação, com espaços. Uma tabulação é um erro.
- Uma linha que termina em `:` sem nada depois abre um bloco.
- Uma linha lógica só continua enquanto um parêntese ou colchete está aberto, como em Python.
- `#` só inicia um comentário quando é seguido de um espaço, do fim da linha ou de `:`, então `#1e1e2e` num bloco
  `style:` é uma cor.
- As linhas `#:` logo acima de uma declaração, de uma linha de propriedade ou de um filho são a sua documentação. O
  gerador as copia para o Python que escreve.

```nml
from navml.widgets.dialog.static_text import StaticText

Banner:
    # An ordinary comment: dropped.
    #: The text shown.  Kept: it documents the property.
    property message: ""

    StaticText:
        x: 1
        width: max(0, parent.width - 2)
        text: parent.message
        style:
            bg: #1e1e2e
```

## Importações e o bloco raiz

Um documento nomeia os seus tipos com linhas Python comuns `from ... import ...`, copiadas literalmente para o módulo
gerado. `import *` e `from __future__` são recusados.

O cabeçalho do bloco raiz nomeia a classe. `Name(Base):` deriva de uma classe importada; um `Name:` sem base deriva
de [`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- O bloco raiz não recebe `id`: ele é `root` em toda expressão.
- Escreva apenas `Banner:`, nunca `Banner(Widget):`; uma base nomeada precisa ser importada.
- O tipo de um filho precisa poder ser construído sem argumentos: um bloco filho é compilado para `Type(parent=self)`.

## Filhos e ids

Um cabeçalho com inicial maiúscula dentro de um bloco é um widget filho. Um `id` o torna um atributo da raiz,
acessível de toda expressão do documento e da metade em Python.

```nml
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

Prompt:
    Label:
        x: 0
        width: 8
        text: "~Q~uery"
        link: query

    InputLine:
        id: query
        x: 9
        width: max(0, parent.width - 9)
```

- Um id é único no documento e não pode encobrir uma propriedade da raiz (`name` é `Widget.name`, então é
  recusado).
- Em Python, o filho é `prompt.query`.

## Linhas de propriedade

`name: expression` define uma propriedade. Uma expressão que lê algo reativo se torna um **vínculo**: ela é avaliada
de novo sempre que o que ela leu muda.

```nml
from navml.widgets.dialog.static_text import StaticText

Status:
    property count: 0

    StaticText:
        id: line
        width: parent.width
        text: "Nothing" if root.count == 0 else str(root.count)
        visible: parent.height > 0
```

Os nomes numa expressão são resolvidos nesta ordem:

| Nome | Significa |
|---|---|
| `self` | o widget em que a linha está |
| `parent` | o pai desse widget |
| `root` | o componente que o documento declara |
| uma propriedade do próprio widget (`width`, `text`) | essa propriedade |
| um `id` | esse filho da raiz |
| qualquer outra coisa | um global: um builtin ou uma importação |

Um nome sozinho significa primeiro a propriedade do próprio widget: dentro de um `Label`, `text` é a legenda do
rótulo mesmo que exista um `id: text`. Escreva `root.text` para chegar ao filho.

Uma linha que não lê nada reativo é uma atribuição simples (`width: 11`). Uma linha que lê um módulo ou objeto
importado (`SETTINGS.interface.clock`) é vinculada, já que isso pode mudar.

## Definido uma vez: `name = expression`

`=` em vez de `:` avalia a expressão uma vez, enquanto o widget é construído, e atribui o resultado. Use-o para uma
propriedade que o próprio widget muda depois (o caminho de um painel, o retângulo de uma janela), o que um vínculo
proibiria.

```nml
from navml.widgets.window import Window

#: Opens at a fixed place; the user moves it afterwards.
ToolWindow(Window):
    x = 4
    y = 2
    width = 40
    height = 12
    title: "Tools"
```

Atribuir sobre um vínculo ativo lança uma exceção, então nada que navega por uma propriedade pode vinculá-la.

## Declarações

Cinco linhas de diretiva declaram coisas na classe da raiz. Todas são linhas do bloco raiz.

```nml
from navml.widgets.dialog.input_line import InputLine

Search:
    #: A new reactive property, with its default.
    property case_sensitive: False

    #: A property a stylesheet sets: its default, then the other values allowed.
    style_property icons: auto | none

    #: Another name for a child's property, read and written through.
    alias query: entry.value

    #: Override a plain class attribute the base already has.
    class default_height: 1

    #: An event class this component emits, created in the generated module.
    event Submitted

    InputLine:
        id: entry
        width: parent.width
```

- Os valores de `property` são expressões; o tipo é inferido do valor padrão.
- Os valores de `style_property` são valores de folha de estilos, não Python: `auto | none`, `0`, `true`.
- Os alvos de `alias` são `id.attribute`, com um nível de profundidade. Um vínculo atribuído por meio de um alias é
  avaliado em relação ao widget que define o alias.
- `class` precisa nomear um atributo que a base já tem, e o seu valor só pode usar as importações.
- `event Submitted` dá à classe uma entrada em `emits` e um nome de tratador, `on_submitted`. Um evento que a metade
  em Python emite é declarado em Python, nunca nos dois lugares.

## Tratadores

`on_<event>: statement` num widget é um tratador de uma linha. O seu único argumento é `event`; ele sempre consome o
evento. `await` é permitido.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

AskDialog(Dialog):
    buttons: "none"
    event Picked

    Button:
        id: pick
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~P~ick"
        on_click: await root.emit(Picked())

    Button:
        id: later
        x: 15
        y: 2
        width: 11
        height: 2
        text: "~L~ater"
        on_click: root.close("later")
```

- Uma linha só pode tratar um evento que a classe do widget emite (`Button` emite `ClickEvent`, por isso
  `on_click`).
- Qualquer coisa com mais de uma instrução é um método na metade em Python, que a linha chama.
- Para iniciar uma caixa de diálogo a partir de um tratador, entregue-a a `spawn`:
  `on_click: root.spawn(root.edit_link())`. Nunca aguarde uma caixa de diálogo dentro de um tratador.

Todo filho com um `id` também ganha um método `on_<id>_<event>` para cada evento que a sua classe emite. O gerado não
faz nada; sobrescreva-o na metade em Python:

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

PathDialog(Dialog):
    Button:
        id: browse
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~B~rowse"
```

```python
# path_dialog.py
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class PathDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.spawn(self.browse())
        return True

    async def browse(self) -> None:
        ...
```

Uma linha `on_click:` explícita nesse filho substitui o caminho por `on_browse_click`.

## A forma inline do filho

O cabeçalho de um filho pode trazer as suas propriedades como argumentos nomeados. Cada um se torna a linha de
propriedade que representa, então o resultado é o mesmo da forma em bloco. Um corpo ainda pode vir em seguida.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

ViewerWindow(Window):
    SubMenu: text='~V~iew', after='File'
        id: view_menu
        tooltip: "What the viewer shows"
        MenuItem: text='~Z~oom', command=ZoomWindow, key='Alt-Z'
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
            tooltip: "Close this window"
```

Não são permitidos no cabeçalho: `id=`, `on_*=` e os blocos (`style`, `keys`, `anchors`, `when`). O bloco raiz não
tem forma inline.

## `style:`

Um bloco `style:` em qualquer widget é um conjunto de declarações de folha de estilos só para esse widget. Ele é
verificado no build; as `$variables` são resolvidas quando o programa roda. Veja [Folhas de estilos](06-stylesheets.md).

```nml
from navml.widgets.dialog.static_text import StaticText

Footer:
    style:
        bg: $dialog-bg

    StaticText:
        width: parent.width
        text: "Ready"
        style:
            fg: yellow
            bold: true
```

## `keys:`

Só na raiz: a tabela de teclas do componente, de especificação de tecla para comando.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` é um acorde: duas teclas em sequência. Veja [Eventos, comandos e teclas](05-events-commands-keys.md).

## `commands:`

Só na raiz: os comandos que este componente trata, uma instrução cada. As linhas `enabled:` e `checked:` abaixo de um
comando dizem quando ele pode ser executado e se um menu o marca.

```nml
from navml.commands import ZoomWindow
from navml.widgets.dialog.commands import Clear
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.window import Window

EditorWindow(Window):
    commands:
        ZoomWindow: root.toggle_zoom()
            checked: root.zoomed
        Clear: root.entry.value = ""
            enabled: root.entry.value != ""

    InputLine:
        id: entry
        x: 1
        y: 1
        width: max(0, parent.width - 2)
```

Cada linha é compilada para o método ao qual o comando é entregue (`on_zoom_window`, `on_clear`). Um tratador que
precisa de mais de uma instrução, ou que precisa recusar o comando, fica em Python.

## `anchors:`

Onde um widget fica, dito em termos de bordas. O build as transforma em vínculos de `x`/`y`/`width`/`height`.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText

Picker:
    StaticText:
        id: heading
        anchors:
            left: 1
            right: 1
            top: 0
        text: "Pick one"

    ListViewer:
        id: list
        anchors:
            left: 1
            right: 1
            below: heading + 1
            bottom: 3

    Button:
        id: ok
        width: 11
        height: 2
        anchors:
            center: horizontal
            bottom: 0
        text: "O~K~"
```

| Chave | Significa |
|---|---|
| `left`, `top` | recuo a partir da borda inicial do pai |
| `right`, `bottom` | recuo a partir da borda final do pai; sozinha, o widget mantém o seu tamanho |
| `after: id + gap`, `below: id + gap` | essa distância além da borda final de um irmão |
| `before: id + gap`, `above: id + gap` | essa distância antes da borda inicial de um irmão |
| um início e um fim no mesmo eixo | esticar entre eles |
| `fill: N` | os quatro recuos |
| `center: horizontal`, `vertical`, `both` | centralizado no pai |

Um lado ancorado não pode também ser escrito como linha de propriedade. Os filhos de um layout são posicionados pelo
layout e não recebem âncoras.

## Blocos `when`

`when CONDITION:` contém linhas de propriedade (e no máximo um bloco `anchors:`) que substituem as do próprio widget
enquanto a condição vale. Cada linha que ele substitui também precisa ser escrita fora dele.

```nml
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

Choice:
    Label:
        x: 2
        y: 1
        width: 14
        when parent.width < 60:
            y: 2
        text: "~M~ode"
        link: mode

    RadioButtons:
        id: mode
        x: 18
        y: 1
        width: max(0, parent.width - 20)
        height: 1
        when parent.width < 60:
            x: 2
            y: 3
            width: max(0, parent.width - 4)
            height: 2
        items: ["~F~ast", "~S~afe"]
```

Vários blocos `when`: vence o primeiro cuja condição vale.

## Nomes reservados

- `self`, `root`, `parent` e `event` têm significado em toda expressão; nenhum id, propriedade ou importação pode
  usá-los.
- `when` é uma palavra-chave; nenhuma propriedade ou id pode ter esse nome.
- Tudo o que o gerador escreve para si mesmo começa com `_`, então qualquer outro nome está livre.

## As legendas são traduzidas

Uma string literal dada a `text`, `title`, `label_text`, `items` ou `prompt` é traduzida automaticamente e acompanha
uma troca de idioma. As strings de outras propriedades (`key:`, `history_id:`) são nomes e ficam como foram escritas.
Veja [Tradução e texto da direita para a esquerda](13-i18n.md).
