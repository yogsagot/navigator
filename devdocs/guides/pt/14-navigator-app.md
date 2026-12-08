<!-- source: c908dedc028d -->
# Por dentro do Navigator

O gerenciador de arquivos é uma aplicação navkit cujo widget raiz é um componente navml. Esta página mostra onde
fica cada coisa e percorre as mudanças feitas com mais frequência: um comando, uma configuração, uma operação de
arquivo.

## Onde fica cada coisa

| Caminho | O quê |
|---|---|
| `navigator/__main__.py` | `main()`, a linha de comando e [`Navigator`](../../reference/navigator/__main__.md#navigator), a aplicação |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), o widget raiz: console, área de trabalho, barra de menus, linha de comando, barra de teclas |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), a janela de dois painéis, dividida em mixins por funcionalidade |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), uma lista de arquivos |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | os comandos, agrupados com os widgets que os tratam |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), cada seção de `navigator.ini` |
| `navigator/lib/` | os modelos: unidades, operações de arquivo, visualizador, editor, configuração |
| `navigator/models/` | as tabelas do banco de dados, um documento de modelo cada |

**Nunca importe um widget de `navigator.__main__`.** Esse módulo já está carregado como `__main__`, e importá-lo pelo
nome cria uma segunda cópia de cada classe. Importe cada widget do seu próprio módulo:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Inicialização

`main()` faz tudo o que toca o disco, nesta ordem, e depois cria a aplicação e a executa:

```python
load_settings(args.config)              # navigator.ini, written with defaults when missing
errorlog.open_log(...)                  # errors.log beside the database
seed_associations()                     # extensions.ini, viewers.ini, menu.ini...
load_keybindings()                      # keybindings.ini over the code's key tables
open_database(args.database)            # navigator.db
language.install(...)                   # the catalogues
plugins = load_plugins(...)             # found and registered, not started yet
app = Navigator(left, right, scheme, terminal=terminal)
app.plugins = plugins
app.run()
```

`Navigator.__init__` não toca o disco, e é por isso que um teste pode criar um diretamente. Ele cria o `Shell`, que
cria a barra de menus, a área de trabalho e o primeiro `Manager`. Depois,
[`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) restaura uma área de trabalho salva,
inicia os timers e, por último, inicia os plugins, sem esperar por eles.

A partir da aplicação, os objetos principais estão a um atributo de distância:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Painéis

Um painel mostra um diretório. Seu lugar é
[`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation), um `Location`, que
funciona em qualquer unidade; `Panel.path` é o mesmo como `Path` local e lança uma exceção em qualquer outra unidade.

```python
panel = app.manager.active_panel
panel.location             # Location: where the listing is
panel.items                # list of DirEntry, ".." first
panel.selected             # the DirEntry under the cursor
panel.marked               # frozenset of tagged names
panel.marked_entries       # the tagged DirEntry objects
app.manager.selection(panel)   # tagged entries, else the one at the cursor

panel.path = some_directory    # go there (a navigation, not a binding)
panel.reload()                 # read the directory again, keeping the cursor
```

A listagem é lida numa thread. Um código que move um painel e depois lê `items` precisa esperar pela leitura (nos
testes, [`LISTED`](16-testing.md#esperando-por-trabalho-numa-thread)).

## Comandos

Um comando é uma pequena classe, uma subclasse de `Event`, com o nome do comando `cm*` do DN quando havia um. Ele não
carrega código; o tratador é um método `on_*` com o nome dele em snake case, no widget que o atende.

```python
from dataclasses import dataclass

from navkit.commands import Command


class MakeDirectory(Command):           # handled by on_make_directory
    title = "MkDir"                     # its caption on the key bar


@dataclass(frozen=True, slots=True)
class Delete(Command):                  # fields make variants: Delete(by_key=True)
    title = "Del"
    by_key: bool = False
```

Uma tecla, um item de menu, a barra de teclas e a paleta de comandos emitem, todos, o comando a partir do widget com
foco; o widget mais próximo que tem um tratador o executa. Um comando que ninguém trata fica acinzentado. Veja
[Eventos, comandos e teclas](05-events-commands-keys.md) para o mecanismo.

## Adicionando um comando, do início ao fim

O exemplo adiciona *Painel > Tamanho da seleção* em Alt+Z ao gerenciador de arquivos.

**1. O comando**, em `navigator/widgets/manager/commands.py` (e no seu `__all__`):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. O tratador.** Um método de mixin inicia o trabalho e retorna na hora; um tratador nunca faz await de um diálogo.

```python
from navkit.i18n import tr, tr_n
from navml.widgets.dialog.dialog import Dialog


class Totals(_Base):                    # a Manager mixin, beside manager.py
    async def on_show_selection_size(self, event: ShowSelectionSize) -> bool:
        self.spawn(self.show_selection_size(self.active_panel))
        return True

    async def show_selection_size(self, panel) -> None:
        entries = self.selection(panel)
        size = sum(entry.size for entry in entries if not entry.is_dir)
        text = tr_n("{n} file, {size} bytes", "{n} files, {size} bytes", len(entries), size=size)
        await Dialog(title=tr("Selection"), prompt=text, buttons="ok").execute(self.application)
```

Algo de uma linha pode ir, em vez disso, na seção `commands:` da marcação, como a maioria dos de `manager.nml`:
`ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Quando ele pode rodar.** `refusal()` retorna o motivo pelo qual não pode, ou `""`; um item de menu mostra o
motivo como sua dica.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. A tecla e o item de menu**, em `manager.nml`: uma linha em `keys:` e um item no menu Painel.

```nml
from navigator.widgets.manager.commands import ShowSelectionSize
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

Manager(Window):
    keys:
        alt+z: ShowSelectionSize

    SubMenu: text='~P~anel', after='Utilities'
        id: panel_menu
        MenuItem: text='Selection si~z~e', command=ShowSelectionSize
            tooltip: "How many bytes the tagged files hold"
```

O item mostra a tecla que a tabela vincula; `key='Alt-Z'` serve apenas para um comando que nenhuma tabela vincula. Um
comando para a aplicação inteira vai em `Navigator.keys` e em `main_menu.nml`.

**5. Regenere e verifique:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

A linha do comando em `keybindings.ini` é o nome da sua classe em snake case, então renomear a classe renomeia o
atalho de teclado do usuário.

## Configurações

Cada configuração é um campo de uma [`Section`](../../reference/navigator/settings.md#section) no `SETTINGS`
compartilhado. Um valor é reativo: o código que o lê num efeito ou num vínculo acompanha uma mudança.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

Na marcação, vincule-se a ele: `visible: SETTINGS.editor.show_options`.

**Adicionar uma** significa um [`Setting`](../../reference/navigator/settings.md#setting) na seção, com o código que
o lê. O tipo do valor padrão decide como o texto do arquivo é interpretado; `doc` é o comentário no arquivo e a dica
na página de configuração.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Uma caixa de seleção precisa então do seu nome no fim da tupla de grupo da página (`BEHAVIOR`, `DISPLAY`) e de um
rótulo no fim dos `items` desse `CheckBoxes` no `.nml` da página de configuração. Uma seção nova também é adicionada a
`SECTIONS` e anotada em `Settings`.

Alterando e salvando, como faz o OK de um diálogo de configuração:

<!-- test -->
```python
from pathlib import Path

from navkit.reactive import effect
from navigator.settings import SETTINGS
from navigator.testing import settle


class Watcher:
    """The effect's owner: it lives as long as this object does."""


fm = SETTINGS.file_manager
seen = []
owner = Watcher()
follow = effect(owner, lambda _: seen.append(fm.beep_after_copy))

fm.beep_after_copy = True
settle()                                   # effects run between batches
assert seen == [False, True]

saved = SETTINGS.save(Path("navigator.ini").resolve(), section="file_manager")
assert "beep_after_copy = yes" in saved.read_text()

follow.dispose()
SETTINGS.reset()
```

`save(section=...)` relê o arquivo e substitui apenas aquela seção, de modo que as edições feitas à mão em outros
lugares sobrevivem. Numa janela que salva com frequência, use `navigator.settings.save_or_say(section, app)`, que
informa uma falha uma única vez.

## Unidades e `Location`

Os arquivos podem estar no disco, num servidor, num arquivo compactado ou na memória. Um
[`Location`](../../reference/navigator/lib/drives/location.md#location) diz onde; a
[unidade](../../reference/navigator/lib/drives/base.md#drive) que `drive_of()` encontra para ele lê e grava lá. Um
código feito para funcionar em qualquer unidade recebe um `Location` e nunca chama `open()` ou `os.*` sobre ele.

<!-- test -->
```python
from pathlib import Path

from navigator.lib.drives import Location, RemoteLocation, drive_of, mount, unmount
from navigator.lib.drives.memory import MemoryDrive

drive = mount(MemoryDrive("demo"))         # the in-memory drive the tests use
try:
    readme = drive.make("/docs/readme.txt", "hello")
    assert str(readme) == "mem://demo/docs/readme.txt"
    assert Location.parse(str(readme)) == readme
    assert not readme.is_local

    folder = readme.parent
    assert drive_of(folder).names(folder) == ["readme.txt"]
    with drive_of(readme).open_read(readme) as file:
        assert file.read() == b"hello"

    try:
        readme.local                      # a local Path only on the disk
    except RemoteLocation:
        pass

    here = Location.of(Path("/tmp"))
    assert here.is_local and here.local == Path("/tmp")
finally:
    unmount(drive.site)
```

Uma unidade declara o que consegue fazer; pergunte antes de oferecer um comando:

```python
from navigator.lib.drives import DriveGone


def why_not_writable(panel) -> str:
    try:
        if not panel.drive.can("write"):
            return tr("The drive is read-only")
    except DriveGone:
        return tr("The connection is closed")
    return ""
```

## Fazendo uma operação de arquivo

Duas regras valem para tudo o que altera arquivos:

- **Fora do loop.** O trabalho roda numa thread por meio de
  [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress), que mostra uma caixa de
  progresso só se demorar. A thread e o loop compartilham um
  [`Job`](../../reference/navigator/lib/system/job.md#job): campos simples e uma flag de parada, nunca um widget ou
  estado reativo.
- **Pelos hooks `file.*`.** Pergunte em `before` (um plugin pode recusar) e avise em `after`, ou um plugin de proteção
  é contornado. Os hooks são declarados em `navigator/lib/plugins/hooks.py`.

Um método de `Manager` iniciado por um tratador, que trunca os arquivos selecionados:

```python
import os

from navkit.hooks import HOOKS
from navkit.i18n import tr
from navigator.lib.plugins.hooks import ask_writes, told_writes
from navigator.lib.system.job import Job
from navigator.lib.system.progress import run_with_progress
from navigator.widgets.editor.loading import progress_box


async def truncate_files(self, panel) -> None:
    paths = [panel.entry_location(entry).local for entry in self.selection(panel)]
    refused = await ask_writes([(path, True) for path in paths], "truncate")
    if refused:
        self.application.root.toast(refused, title=tr("Truncate"))
        return

    job = Job()
    job.position, job.total, job.cancellable = 0, len(paths), True

    def work() -> list:                    # on a thread: no widgets here
        done = []
        for path in paths:
            if job.stopped:
                break
            os.truncate(path, 0)
            done.append(path)
            job.position += 1
        return done

    done = await run_with_progress(self.application, work, job, lambda: progress_box(job, tr("Truncating")))
    told_writes(done, "truncate")
    panel.reload()
```

Uma operação com um hook próprio (copiar, excluir, mkdir, renomear...) usa `HOOKS.before(name, **payload)` e
`HOOKS.fire(name, **payload)` diretamente, como faz o F7:

<!-- test -->
```python
import asyncio
from pathlib import Path

from navkit.hooks import HOOKS
from navigator.lib.drives import Location
from navigator.widgets.file_ops.make_directory import make_directory_in

base = Path(".").resolve()
told = []


def no_tmp(call):
    if call["name"].startswith("tmp"):
        call.veto("No tmp directories here")


guard = HOOKS.on("file.mkdir", no_tmp, phase="before")
watch = HOOKS.on("file.mkdir", lambda call: told.append(call["made"]))
try:
    assert asyncio.run(make_directory_in(None, base, "tmp1")) is None    # refused
    made = asyncio.run(make_directory_in(None, base, "docs/2026"))
finally:
    guard.cancel()
    watch.cancel()

assert not (base / "tmp1").exists()
assert made.made == [Location.of(base / "docs"), Location.of(base / "docs" / "2026")]
assert told == [made.made]
```

Um worker que precisa perguntar a partir da sua thread usa `navigator.lib.plugins.hooks.asker(job, origin)`, que leva
a pergunta ao loop por meio do job. As tarefas demoradas de cópia e de exclusão são os exemplos mais completos:
`navigator/lib/file_ops/filecopy.py` e `fileerase.py`.

## Modelos e o banco de dados

As tabelas do Navigator são documentos de modelo em `navigator/models/`, um diretório cada, construídos como
qualquer componente:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Use-os pela classe; o banco de dados é aberto em `main()`, e cada teste recebe um `:memory:` vazio.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

As consultas são rápidas, mas ainda são acesso a disco: a partir de um tratador, faça poucas, e faça o trabalho em
massa numa thread. [O banco de dados](12-database.md) cobre modelos, consultas e migração.
