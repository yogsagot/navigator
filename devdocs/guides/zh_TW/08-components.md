<!-- source: 2211cbe34092 -->
# 元件

元件就是一個控制項類別，以標記、Python 或兩者撰寫。本頁說明兩半如何配合、檔案放在哪裡，以及如何建置它們。

## 檔案

`navml/widgets/dialog/label/` 存放一個兩半都有的元件：

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` 得到的是合併後的類別。匯入時，產生的類別會成為手寫類別的基底，所以 `label.py` 能看到標記宣告的每個屬性和子控制項。

對匯入元件的人來說，這三種形式可以互換：

| 形式 | 範例 | 使用時機 |
|---|---|---|
| 只有標記 | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | 它只宣告並擺放子控制項 |
| 只有 Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | 它宣告的東西沒有一樣用標記表達會更好 |
| 兩者都有 | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label)、[`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | 它有子控制項*而且*要繪製，或需要方法 |

## 兩半

標記那一半：

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

手寫的那一半指名與標記相同的類別和相同的基底，絕不指名產生的類別：

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- 手寫的 `__init__` 先呼叫 `super().__init__(**kwargs)`；呼叫之後，每個帶有 `id` 的子控制項都已存在。
- 元件宣告的屬性以關鍵字引數傳入：`Label(text="~N~ame", link=entry)`。未知的關鍵字會引發例外。
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) 在整棵樹（包括衍生文件的子控制項）都存在之後執行一次。需要所有子控制項、但不需要應用程式的工作，請覆寫它來做。
- 標記的運算式所讀取的屬性必須在標記中宣告（`property`），不能只在 Python 中宣告。

## 目錄和 `__init__.py`

每個元件都有一個以其模組命名的目錄，裡面的檔案沿用這個名稱。目錄的 `__init__.py` 重新匯出該類別：

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

元件套件在自己的 `__init__.py` 中註冊一次，這樣匯入時就能找到它的標記：

```python
import navml

navml.register(__name__)
```

元件會分組（`navml/widgets/dialog/`、`navml/widgets/menu/`、`navigator/widgets/manager/`）。群組的 `__init__.py` 只放一段 docstring，別無其他：匯入一個元件不得連帶匯入它的鄰居，因為建置一份文件時會匯入它所使用的元件。

## 建置

編輯任何 `.nml` 之後都要重新產生。請列出每個含有標記的套件：

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` 不寫入任何檔案，當產生的檔案與其標記不再相符時以狀態 1 結束。`.pyi` stub 也會複製手寫那一半的方法和匯入，所以編輯元件的 `.py`（或它的某個混入類別（mixin））同樣可能讓它過時：在那之後也要重新建置。

- 產生的檔案以 `# navml: generated` 開頭，而且只有在以它開頭時才會被覆寫。
- 絕不手動編輯 `*_nml.py` 或 `.pyi`；下一次建置會取代它們。
- 單獨的 `python -m navml build` 只建置已安裝的 `navml` 套件。

同樣的建置也是一個函式：[`navml.build.build()`](../../reference/navml/build.md#build)。下面的程式在一個用完即丟的套件中建置一個元件並使用它：

<!-- test -->
```python
import importlib
import sys
import textwrap
from pathlib import Path

from navml.build import build

package = Path("greeting")
component = package / "greeter"
component.mkdir(parents=True)
(package / "__init__.py").write_text("import navml\nnavml.register(__name__)\n")
(component / "__init__.py").write_text("from greeting.greeter.greeter import Greeter\n")
(component / "greeter.nml").write_text(textwrap.dedent("""\
    from navml.widgets.dialog.static_text import StaticText

    Greeter:
        property who: "world"

        StaticText:
            id: line
            width: parent.width
            text: "Hello, " + root.who
"""))
(component / "greeter.py").write_text(textwrap.dedent("""\
    from navkit.widget import Widget


    class Greeter(Widget):
        def shout(self) -> str:
            return self.line.text.upper()
"""))

report = build([package])
assert sorted(p.name for p in report.written) == ["greeter.pyi", "greeter_nml.py"]

sys.path.insert(0, ".")
try:
    from greeting.greeter import Greeter

    greeter = Greeter(who="Ada", width=20)
    assert greeter.line.text == "Hello, Ada"
    greeter.who = "Grace"
    assert greeter.shout() == "HELLO, GRACE"
finally:
    sys.path.remove(".")
    for name in [m for m in sys.modules if m.startswith("greeting")]:
        del sys.modules[name]
    importlib.invalidate_caches()
```

## 從元件衍生

文件可以像衍生任何類別一樣衍生自另一個元件。它自己的子控制項在基底的子控制項之後建置，它的屬性行設定基底所宣告的屬性：

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: F7: make a directory.
MkdirDialog(Dialog):
    modal_width: 52
    modal_height: 8
    title: "Make directory"

    Field:
        id: entry
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~D~irectory name"
        label_width: 21
        history_id: "mkdir"
```

```python
# mkdir_dialog.py
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class MkdirDialog(Dialog):
    def accept(self) -> Any:
        return self.entry.value.strip() or None
```

`modal_width: 52` 賦值的是基底用來繫結其幾何的屬性。改寫成 `width: 52` 會對基底的繫結賦值，因而引發例外。

## 只有 Python 的元件

沒有標記的元件，就是元件目錄中的一個普通類別，搭配同樣的 `__init__.py`。它和任何 `Widget` 一樣接受關鍵字引數：

```python
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget


class Meter(Widget):
    """A bar as wide as *value* out of *total*."""

    value: int = reactive(0)
    total: int = reactive(100)

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.height = 1

    def render(self, surface: Surface) -> None:
        filled = self.width * self.value // max(1, self.total)
        surface.draw_text(0, 0, "#" * filled, self.style, self.width)
```

## 把大類別拆分成混入類別

太大而無法放進一個檔案的手寫那一半，依功能拆分成元件目錄中的 [`Mixin`](../../reference/navkit/widget.md#mixin) 模組。每個模組只放方法；狀態、`keys` 和 `checks` 留在類別中。

```text
manager/manager/
    manager.nml
    manager.py         class Manager(Copying, Views, Window)
    copying.py         class Copying(_Base)
    views.py           class Views(_Base)
```

```python
# copying.py
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from navigator.widgets.manager.manager import Manager as _Base
else:
    from navkit.widget import Mixin as _Base


class Copying(_Base):
    async def on_copy(self, event) -> bool:
        self.spawn(self.copy_files())
        return True

    async def copy_files(self) -> None:
        ...
```

```python
# manager.py
from navml.widgets.window import Window

from navigator.widgets.manager.manager.copying import Copying
from navigator.widgets.manager.manager.views import Views


class Manager(Copying, Views, Window):
    ...
```

- 混入類別在基底清單中排在前面；標記的基底排在最後。
- 混入類別不得宣告 `keys`、`checks`、`enables` 或任何 `reactive`/`computed`；匯入時會拒絕。
- 每個 `on_*` 方法都是 `async def`，在混入類別中也一樣。
- 多個混入類別共用的輔助函式放在同層的模組（`helpers.py`）中，而不是類別的 `.py` 中，那樣會造成循環匯入。
- 拆分過的純 Python 類別（沒有 `.nml`）會得到一個產生的 `<stem>_surface.pyi`，它的混入類別在 `TYPE_CHECKING` 下以 `_Base` 匯入它；由 `navml build` 寫出。
