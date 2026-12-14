<!-- source: 4c2eabd8dc21 -->
# Toast

一時的な通知です。何かが起きたこと、たとえばバックグラウンドのコピーが終わったことを伝える小さな枠付きのボックスで、数秒後またはクリックで自然に消えます。キーボードを受け取ることはなく、答えを待つこともありません。答えが必要なら [Dialog](dialog.md) を使います。

![画面の右下に、Copy というタイトルで「12 files copied」と表示するトースト](../../en/widgets/shots/toast.svg)

## マークアップで

トーストは何かが起きたときに作られるので、宣言するのではなくハンドラから表示します。それでもウィンドウはトースト専用の場所を持たせることができます:

```nml
from navml.widgets.toast import Toast

#: A board with a toast pinned to its bottom right, shown while there is news.
Board:
    #: The last thing that happened; "" for nothing.
    property news: ""

    Toast:
        id: note
        visible: root.news != ""
        text: root.news
        title: "News"
        seconds: 0.0
        width: self.natural_width
        height: 3
        x: max(0, parent.width - self.width - 1)
        y: max(0, parent.height - 3)
```

`seconds: 0.0` にすると、宣言したトーストはずっと残ります。自然に消えたトーストはツリーから取り除かれ、次に表示するものがマークアップに残らなくなるからです。

## Python で

<!-- shot: 44x8 -->
```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def example() -> Toast:
    toast = Toast("12 files copied", title="Copy", seconds=0.0)  # 0: stays up, for the picture
    toast.height = bind(lambda t: 3)            # bound: the root sizes what it holds unless told
    toast.width = bind(lambda t: t.natural_width)
    toast.x = bind(lambda t: max(0, t.parent.width - t.width - 1) if t.parent else 0)
    toast.y = bind(lambda t: max(0, t.parent.height - t.height) if t.parent else 0)
    return toast
```

表示する先のウィジェット (通常はルート) に追加します: `app.root.add(toast)`。高さと幅は代入せずバインドします。そうしないとルートのレイアウトがトーストを画面と同じ大きさにしてしまいます。リサイズしても隅に留まるよう、`x` と `y` もバインドします。トーストはマウントされた時点から `seconds` を数え、その時間が過ぎるかクリックされると自分自身を取り除きます。それを知るには `gone` に呼び出し可能オブジェクトを与えます。積み重なったトーストの隙間を詰めるのに使えます:

```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def show(root, text):
    toast = Toast(text, title="Done")                # five seconds, then gone
    toast.height = bind(lambda t: 3)
    toast.width = bind(lambda t: t.natural_width)
    toast.x, toast.y = 1, 1
    toast.gone = lambda t: print("gone:", t.text)
    return root.add(toast)
```

`dismiss()` はトーストをすぐに取り除きます。

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `text` | `""` | 1 行で表示する内容。 |
| `title` | `""` | ウィンドウのタイトルと同じく上端に表示されます。 |
| `seconds` | `5.0` (`TOAST_SECONDS`) | 表示し続ける時間。`0.0` 以下ならクリックされるまで。float で、`seconds=0` は拒否されます。 |
| `natural_width` | 算出値 | 望ましい幅。テキストの両側に空白と枠を加えた幅、またはタイトルに必要な幅です。 |
| `gone` | `None` | トーストが消えた後に、そのトーストを引数に呼ばれます。 |

高さは 3 行です。左クリックすると消えます。色はスタイルシートの `Toast` ルールのもので、Navigator のテーマではツールチップの色です。

## 関連項目

- [ライブラリリファレンスの `Toast`](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md): もう 1 つの、自然に現れて消えるボックス
- 答えを待つメッセージには [Dialog](dialog.md)
