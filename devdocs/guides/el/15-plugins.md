<!-- source: e62469c39342 -->
# Γράφοντας ένα πρόσθετο

Ένα πρόσθετο είναι ένα πακέτο Python με ένα `plugin.toml`, που φορτώνεται όταν ξεκινά ο Navigator. Αυτή η σελίδα
χτίζει ένα από το μηδέν ως μια εντολή με τεστ· το [PLUGINS.md](../../../PLUGINS.md) είναι η πλήρης αναφορά για ό,τι
μπορεί να καταχωρίσει ένα πρόσθετο, και τα
[`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) και
[`plugins/git`](../../../plugins/git/README.md) είναι πρόσθετα που λειτουργούν.

## Ξεκινήστε από τον σκελετό

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Από ένα αντίγραφο του αποθετηρίου (checkout), το `nav` είναι `./venv/bin/python -m navigator`. Το έργο που γράφει:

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

Ο Navigator το διαβάζει χωρίς να εισαγάγει το πρόσθετο, έτσι ένα απενεργοποιημένο ή ασύμβατο πρόσθετο δεν τρέχει
ποτέ.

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

## Η κλάση του προσθέτου

Το `entry` ονομάζει μια υποκλάση του [`Plugin`](../../reference/navigator/plugin.md#plugin). Και οι τρεις μέθοδοι
είναι προαιρετικές:

- Η `register()` τρέχει κατά την εκκίνηση, πριν από οποιαδήποτε οθόνη: εγγραφή σε άγκιστρα, καταχώριση εντολών και
  ειδών παραθύρων.
- Η `start(app)` τρέχει μόλις σχεδιαστεί η επιφάνεια εργασίας: προσθήκη στοιχείων μενού και πλήκτρων.
- Η `stop(app)` τρέχει κατά την έξοδο.

Ό,τι γίνεται μέσω του `self.host` (ενός [`Host`](../../reference/navigator/lib/plugins/README.md#host)) αναιρείται
όταν το πρόσθετο σταματά ή αποτυγχάνει, οπότε η `stop` σπάνια έχει δουλειά να κάνει.

Ένα πρόσθετο με μια ρύθμιση, μια εντολή σε στοιχείο μενού και σε πλήκτρο, και ένα άγκιστρο που αρνείται μια
διαγραφή:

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

Σημειώσεις:

- Η `register_command` είναι για εντολή που δεν τη χειρίζεται κανένα widget· ο χειριστής είναι
  `async def handler(app, command)`. Δώστε `refusal=lambda app, command: "..."` για να τη γκριζάρετε με έναν λόγο.
- Η `register_keys` συμπληρώνει μόνο ελεύθερα πλήκτρα, και οι αντιστοιχίσεις του ίδιου του χρήστη υπερισχύουν.
  Αντιστοιχίστε στο `type(app)` για πλήκτρο που λειτουργεί παντού, ή σε μια κλάση widget (`Manager`, `FileEditor`)
  για πλήκτρο που λειτουργεί εκεί.
- Κάθε όνομα που ανήκει στο πρόσθετο ξεκινά με `plugin_<id>`: ενότητες ρυθμίσεων, πίνακες, φύλλα στυλ, είδη
  παραθύρων.
- Χρησιμοποιήστε την `navkit.i18n.tr` για κάθε λεζάντα και συμπεριλάβετε καταλόγους στο `locales/`.
- Τα άγκιστρα, τα δεδομένα τους (payload) και ποια μπορούν να δεχτούν βέτο αναφέρονται στο
  [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

Οι κανόνες που τηρεί κάθε χειριστής είναι αυτοί του ίδιου του Navigator: χειριστές `async def`, κανένας δίσκος ή
δίκτυο στον βρόχο (`asyncio.to_thread`), ένας διάλογος που ξεκινά με `spawn` αντί να περιμένεται με await.

## Σήμανση

Ένα πρόσθετο μπορεί να περιέχει συστατικά `.nml` (το `hello_dialog/` του σκελετού). Ο Navigator δεν μεταγλωττίζει
ποτέ σήμανση όταν φορτώνει ένα πρόσθετο, οπότε τα παραγόμενα μισά διανέμονται μαζί του:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Φόρτωσή του

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Άλλα σημεία όπου ψάχνει ο Navigator: το `plugins/` δίπλα στο `navigator.ini` (ένας κατάλογος ανά πακέτο
προσθέτου), τα πρόσθετα που έβαλε η `nav plugin install` στο `~/.local/share/navigator/plugins/`, και τα
εγκατεστημένα πακέτα με σημείο εισόδου (entry point) `navigator.plugins`. Ένα πρόσθετο που αποτυγχάνει στην εισαγωγή
ή εγείρει εξαίρεση παραλείπεται, με το σφάλμα στο `errors.log` και μια ειδοποίηση (toast)· δεν σταματά ποτέ τον
Navigator.

## `nav plugin check`

Τρέξτε το πριν από κάθε έκδοση· το ίδιο πρέπει να κάνει και το CI.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Κάθε πρόβλημα είναι μία γραμμή, *error* για ό,τι εμποδίζει το πρόσθετο να φορτωθεί ή να καταχωριστεί στον
κατάλογο, *warning* για τα υπόλοιπα· ο κωδικός εξόδου είναι 1 όταν υπάρχει σφάλμα.

## Τεστ του προσθέτου

Το [`navigator.testing`](../../reference/navigator/testing.md) δεν χρειάζεται pytest. Το
[`Sandbox`](../../reference/navigator/testing.md#sandbox) βάζει κάθε κατάλογο XDG, τις ρυθμίσεις, τη βάση δεδομένων
και τα άγκιστρα σε μια κατάσταση μίας χρήσης, και η [`plugin_app()`](../../reference/navigator/testing.md#plugin_app)
χτίζει έναν Navigator σε ψεύτικο τερματικό με το πρόσθετο φορτωμένο από τον πραγματικό φορτωτή. Η `run_app` ξεκινά
το πρόσθετο και το σταματά στο τέλος.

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

Το ίδιο, εκτελεσμένο στο παράδειγμα προσθέτου: το F8 σε προστατευμένο αρχείο απορρίπτεται, και το αρχείο μένει.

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

Ο οδηγός [Δοκιμές](16-testing.md) καλύπτει τη `run_app`, το `Until` και τις άλλες αναμονές.

## Δημοσίευση

Χτίστε το wheel (`python -m build`), δημοσιεύστε το στο PyPI ή σε μια έκδοση στο GitHub, και ανοίξτε ένα pull
request που προσθέτει το `plugin-index/entries/<id>.toml`· τότε η `nav plugin install <id>` το βρίσκει. Τα βήματα
βρίσκονται στο [PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
