<!-- source: e62469c39342 -->
# დანამატის დაწერა

დანამატი არის Python-ის პაკეტი ფაილით `plugin.toml`, რომელიც Navigator-ის გაშვებისას იტვირთება. ეს გვერდი დანამატს ნულიდან აწყობს ტესტით შემოწმებულ ბრძანებამდე; [PLUGINS.md](../../../PLUGINS.md) არის სრული ცნობარი იმისა, რისი რეგისტრაციაც შეუძლია დანამატს, ხოლო [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) და [`plugins/git`](../../../plugins/git/README.md) მომუშავე დანამატებია.

## დაიწყეთ ჩონჩხიდან

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

რეპოზიტორიის ასლიდან `nav` არის `./venv/bin/python -m navigator`. პროექტი, რომელსაც ის ქმნის:

```
navigator-plugin-hello/
  pyproject.toml                 # builds the wheel; the navigator.plugins entry point
  navigator_plugin_hello/
    plugin.toml                  # what the plugin is
    __init__.py                  # the Plugin subclass plugin.toml names
    hello_dialog/                # a .nml component with its generated halves
    locales/                     # translations
    docs/en/README.md            # its F1 page
  tests/test_plugin.py
```

## `plugin.toml`

Navigator მას დანამატის იმპორტის გარეშე კითხულობს, ამიტომ გამორთული ან შეუთავსებელი დანამატი არასოდეს გაეშვება.

```toml
id = "hello"                     # lower-case letters and digits: owns every name plugin_hello*
name = "Hello"
version = "0.1.0"
api = 1                          # navigator.plugin.API_VERSION it was written for
entry = "navigator_plugin_hello:HelloPlugin"
description = "Says hello"
license = "MIT"

[data]                           # what `nav plugin remove --purge` deletes
settings = true
tables = false
keybindings = false
```

## დანამატის კლასი

`entry` ასახელებს [`Plugin`](../../reference/navigator/plugin.md#plugin)-ის ქვეკლასს. სამივე მეთოდი არასავალდებულოა:

- `register()` გაშვებისას სრულდება, ნებისმიერ ეკრანამდე: გამოიწერეთ ჰუკები, დაარეგისტრირეთ ბრძანებები და ფანჯრების სახეები.
- `start(app)` სრულდება, როგორც კი სამუშაო მაგიდა დაიხატება: დაამატეთ მენიუს პუნქტები და ღილაკები.
- `stop(app)` სრულდება გასვლისას.

ყველაფერი, რაც `self.host`-ის (ობიექტი [`Host`](../../reference/navigator/lib/plugins/README.md#host)) მეშვეობით კეთდება, უქმდება, როცა დანამატი ჩერდება ან მარცხდება, ამიტომ `stop`-ს იშვიათად აქვს საქმე.

დანამატი პარამეტრით, ბრძანებით მენიუს პუნქტზე და ღილაკზე, და ჰუკით, რომელიც წაშლაზე უარს ამბობს:

```python
from __future__ import annotations

from typing import Any, cast

from navkit.commands import Command
from navkit.i18n import tr

from navigator.plugin import Plugin
from navigator.settings import SETTINGS, Section, Setting


class HelloData(Section):
    """[plugin_hello] in navigator.ini."""

    name = "plugin_hello"
    title = "Hello"

    greeting: str = Setting("Hello from a plugin", doc="What the Hello box says")
    keep_mask: str = Setting("*.keep", doc="Names F8 refuses to erase")


def settings() -> HelloData:
    return cast(HelloData, getattr(SETTINGS, HelloData.name))


class ShowHello(Command):
    """Utilities > Hello: its title is what the command palette lists."""

    title = "Hello"


async def show_hello(app: Any, command: ShowHello) -> None:
    """Runs on the loop: start the dialog, never wait for it here."""
    from navml.widgets.dialog.dialog import Dialog

    app.shell.spawn(Dialog(title=tr("Hello"), prompt=settings().greeting, buttons="ok").execute(app))


def refuse_kept(call: Any) -> None:
    """file.erase, before: a match refuses the whole erase, and Navigator shows the reason."""
    import fnmatch

    kept = [source.name for source in call["sources"] if fnmatch.fnmatch(source.name, settings().keep_mask)]
    if kept:
        call.veto(tr("Kept: {names}").format(names=", ".join(kept)))


class HelloPlugin(Plugin):
    sections = (HelloData,)             # registered for it before register()

    def register(self) -> None:
        self.host.register_command(ShowHello, show_hello)
        self.host.on("file.erase", refuse_kept, phase="before")

    async def start(self, app: Any) -> None:
        self.host.add_menu_item(app.shell.menu.utilities, tr("~H~ello..."), ShowHello)
        self.host.register_keys(type(app), {"ctrl+shift+h": ShowHello})
```

შენიშვნები:

- `register_command` განკუთვნილია ბრძანებისთვის, რომელსაც არცერთი ვიჯეტი არ ამუშავებს; დამმუშავებელია `async def handler(app, command)`. გადაეცით `refusal=lambda app, command: "..."`, რომ ბრძანება მიზეზის მითითებით ნაცრისფერი გახდეს.
- `register_keys` მხოლოდ თავისუფალ ღილაკებს ავსებს, და მომხმარებლის საკუთარი მინიჭებები უპირატესია. მიაბით `type(app)`-ზე ღილაკი, რომელიც ყველგან მუშაობს, ან ვიჯეტის კლასზე (`Manager`, `FileEditor`) ღილაკი, რომელიც იქ მუშაობს.
- ყოველი სახელი, რომელიც დანამატს ეკუთვნის, იწყება `plugin_<id>`-ით: პარამეტრების სექციები, ცხრილები, სტილების ცხრილები, ფანჯრების სახეები.
- ყოველი წარწერისთვის გამოიყენეთ `navkit.i18n.tr` და კატალოგები `locales/`-ში მიაყოლეთ.
- ჰუკები, მათი მონაცემები და ის, რომელთა დაბლოკვა (ვეტო) შეიძლება, ჩამოთვლილია [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens)-ში.

წესები, რომლებსაც ყოველი დამმუშავებელი იცავს, Navigator-ისავეა: `async def` დამმუშავებლები, არანაირი დისკი ან ქსელი ციკლზე (`asyncio.to_thread`), დიალოგი `spawn`-ით გაშვებული და არა მოლოდინით.

## მარკირება

დანამატს შეიძლება ჰქონდეს `.nml` კომპონენტები (ჩონჩხის `hello_dialog/`). Navigator დანამატის ჩატვირთვისას მარკირებას არასოდეს აკომპილირებს, ამიტომ გენერირებული ნახევრები დანამატთან ერთად მიეწოდება:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## ჩატვირთვა

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

სხვა ადგილები, სადაც Navigator ეძებს: `plugins/` `navigator.ini`-ის გვერდით (თითო საქაღალდე დანამატის თითო პაკეტისთვის), დანამატები, რომლებიც `nav plugin install`-მა `~/.local/share/navigator/plugins/`-ში ჩადო, და დაინსტალირებული პაკეტები `navigator.plugins` შესვლის წერტილით. დანამატი, რომლის იმპორტიც ვერ ხერხდება ან რომელიც გამონაკლისს აგდებს, გამოტოვებულია, შეცდომით `errors.log`-ში და ამომხტარი შეტყობინებით (toast); ის Navigator-ს არასოდეს აჩერებს.

## `nav plugin check`

გაუშვით ყოველი გამოშვების წინ; CI-მაც უნდა გაუშვას.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

ყოველი პრობლემა ერთი სტრიქონია: *error* — ის, რაც დანამატის ჩატვირთვას ან სიაში მოხვედრას უშლის ხელს, *warning* — დანარჩენი; გასვლის სტატუსი შეცდომისას 1-ია.

## ტესტირება

[`navigator.testing`](../../reference/navigator/testing.md)-ს pytest არ სჭირდება. [`Sandbox`](../../reference/navigator/testing.md#sandbox) ყველა XDG საქაღალდეს, პარამეტრებს, მონაცემთა ბაზას და ჰუკებს დროებით, გადასაგდებ მდგომარეობაში აყენებს, ხოლო [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) აწყობს Navigator-ს ყალბ ტერმინალზე, დანამატით, რომელიც ნამდვილმა ჩამტვირთავმა ჩატვირთა. `run_app` დანამატს უშვებს და ბოლოს აჩერებს.

```python
from pathlib import Path

from navkit.events import KeyEvent
from navigator.testing import Sandbox, Until, plugin_app, run_app

PACKAGE = Path(__file__).resolve().parent.parent / "navigator_plugin_hello"


def started(app) -> bool:
    return app.plugins.get("hello").state == "started"


def test_the_key_opens_the_box(tmp_path):
    with Sandbox(tmp_path):
        app = plugin_app(PACKAGE)
        seen = {}
        run_app(app, [
            Until(started),
            KeyEvent("h", ctrl=True, shift=True),
            Until(lambda a: a.modal is not None),
            lambda a: seen.update(prompt=str(a.modal.prompt)),
            KeyEvent("escape"),
        ])
        assert seen["prompt"] == "Hello from a plugin"
        assert app.plugins.get("hello").state == "stopped"
```

იგივე, მაგალითის დანამატზე გაშვებული: F8 დაცულ ფაილზე უარყოფილია, და ფაილი რჩება.

<!-- test -->
```python
from pathlib import Path

import navigator
from navkit.events import KeyEvent
from navigator.testing import Sandbox, Until, plugin_app, run_app

PACKAGE = Path(navigator.__file__).parent.parent / "examples/plugins/protect/navigator_plugin_protect"
files = Path("files").resolve()
files.mkdir()
(files / "notes.keep").write_text("keep me")


def started(app) -> bool:
    return app.plugins.get("protect").state == "started"


with Sandbox(Path("home").resolve()):
    app = plugin_app(PACKAGE, directory=files)
    toasts = []
    run_app(app, [
        Until(started),
        lambda a: setattr(a.shell, "toast", lambda text, **kw: toasts.append(text)),
        Until(lambda a: a.manager.left.items),
        KeyEvent("end"),                        # the cursor on notes.keep
        KeyEvent("f8"),
        Until(lambda a: a.modal is not None),   # the Delete box
        KeyEvent("enter"),
        Until(lambda a: toasts),
    ])

assert (files / "notes.keep").exists()
assert toasts == ["Protected: notes.keep"]
assert app.plugins.get("protect").state == "stopped"
```

გვერდი [ტესტირება](16-testing.md) აღწერს `run_app`-ს, `Until`-ს და სხვა მოლოდინებს.

## გამოქვეყნება

ააწყვეთ wheel (`python -m build`), გამოაქვეყნეთ ის PyPI-ზე ან GitHub-ის რელიზში და გახსენით pull request, რომელიც ამატებს `plugin-index/entries/<id>.toml`-ს; ამის შემდეგ `nav plugin install <id>` მას იპოვის. ნაბიჯები აღწერილია [PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin)-ში.
