<!-- source: 2211cbe34092 -->
# コンポーネント

コンポーネントとは 1 つのウィジェットクラスで、マークアップ、Python、またはその両方で書かれます。このページでは、2 つの半分がどう組み合わさるか、ファイルをどこに置くか、どうビルドするかを説明します。

## ファイル

`navml/widgets/dialog/label/` には両方の半分を持つコンポーネントがあります。

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` はマージされたクラスを返します。インポート時に、生成されたクラスが手書きのクラスの基底になるので、`label.py` からはマークアップが宣言するすべてのプロパティと子が見えます。

コンポーネントをインポートする側にとって、3 つの形は互いに置き換えが利きます。

| 形 | 例 | 使う場面 |
|---|---|---|
| マークアップのみ | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | 子を宣言して配置するだけのとき |
| Python のみ | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | マークアップの方がうまく書けるものを何も宣言しないとき |
| 両方 | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label)、[`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | 子を持ち、*かつ*描画する、またはメソッドが必要なとき |

## 2 つの半分

マークアップの半分:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

手書きの半分は、マークアップと同じクラス名と同じ基底を名指しします。生成されたクラスを名指すことは決してありません。

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- 手書きの `__init__` は最初に `super().__init__(**kwargs)` を呼びます。その後には `id` を持つすべての子が存在します。
- コンポーネントの宣言済みプロパティはキーワード引数として渡されます: `Label(text="~N~ame", link=entry)`。未知のキーワードは例外を送出します。
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) は、派生ドキュメントの子も含めてツリー全体が存在した時点で一度実行されます。すべての子が必要だがアプリケーションは不要な処理のためにオーバーライドします。
- マークアップの式が読むプロパティは、Python だけでなくマークアップで宣言しなければなりません (`property`)。

## ディレクトリと `__init__.py`

各コンポーネントはモジュール名を付けたディレクトリを持ち、ファイル名もその名前を繰り返します。ディレクトリの `__init__.py` はクラスを再エクスポートします。

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

コンポーネントのパッケージは、自身の `__init__.py` で一度だけ自分を登録します。こうするとインポート時にマークアップが見つかります。

```python
import navml

navml.register(__name__)
```

コンポーネントはグループにまとめられます (`navml/widgets/dialog/`、`navml/widgets/menu/`、`navigator/widgets/manager/`)。グループの `__init__.py` は docstring だけを持ち、他には何も持ちません。ドキュメントのビルドは使うコンポーネントをインポートするので、1 つのコンポーネントをインポートしたときに隣のコンポーネントまでインポートされてはならないからです。

## ビルド

`.nml` を編集したら、再生成します。マークアップを持つパッケージをすべて名指ししてください。

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` は何も書き込まず、生成されたファイルがマークアップと一致しなくなっていれば 1 で終了します。`.pyi` スタブは手書きの半分のメソッドとインポートもコピーするので、コンポーネントの `.py` (またはそのミックスインのいずれか) を編集してもスタブが古くなることがあります。その後にも再ビルドしてください。

- 生成されたファイルは `# navml: generated` で始まり、そうである場合にだけ上書きされます。
- `*_nml.py` や `.pyi` を手で編集しないでください。次のビルドで置き換えられます。
- 引数なしの `python -m navml build` は、インストール済みの `navml` パッケージだけをビルドします。

同じビルドは関数 [`navml.build.build()`](../../reference/navml/build.md#build) としても使えます。次の例は、使い捨てのパッケージでコンポーネントをビルドして使います。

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

## コンポーネントから派生する

ドキュメントは、普通のクラスと同じように別のコンポーネントから派生できます。自身の子は基底の子の後に構築され、プロパティ行は基底が宣言するものを設定します。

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

`modal_width: 52` は、基底がジオメトリのバインドに使うプロパティに代入します。代わりに `width: 52` と書くと、基底のバインディングの上に代入することになり、例外を送出します。

## Python のみのコンポーネント

マークアップのないコンポーネントは、コンポーネントディレクトリにある普通のクラスで、同じ `__init__.py` を持ちます。どの `Widget` とも同じようにキーワード引数を受け取ります。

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

## 大きなクラスをミックスインに分割する

1 つのファイルには大きすぎる手書きの半分は、機能ごとにコンポーネントディレクトリ内の [`Mixin`](../../reference/navkit/widget.md#mixin) モジュールに分割します。各モジュールが持つのはメソッドだけで、状態、`keys`、`checks` はクラスに残します。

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

- 基底の並びではミックスインが先で、マークアップの基底が最後です。
- ミックスインは `keys`、`checks`、`enables`、また `reactive`/`computed` を宣言できません。宣言するとインポート時に拒否されます。
- `on_*` メソッドは、ミックスインでも他のどこでも、すべて `async def` です。
- 複数のミックスインが共有するヘルパーは、クラスの `.py` ではなく兄弟モジュール (`helpers.py`) に置きます。クラスの `.py` に置くと循環インポートになります。
- 分割された Python のみのクラス (`.nml` なし) には生成された `<stem>_surface.pyi` があり、ミックスインは `TYPE_CHECKING` の下でそれを `_Base` としてインポートします。これは `navml build` が書き出します。
