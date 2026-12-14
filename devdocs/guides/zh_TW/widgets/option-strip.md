<!-- source: 0c7682ce2495 -->
# OptionStrip

一列視窗的選項，每個選項是方括號中的一個簡短標籤，開啟時會亮起，點按即可切換，就像編輯器和檢視器底部框線上的那些：`═[↩]═[¶]═`。每個項目都是一個命令：它是否亮起取決於命令的 `checks` 回答，是否變灰取決於 `enables`，所以選項列與選單永遠不會不一致。

![一個視窗，底部框線上有選項列，Wrap 亮起而 Hidden 沒有](../../en/widgets/shots/option-strip.svg)

## 在標記中

```nml
from navml.widgets.option_strip import OptionStrip
from navml.widgets.window import Window

#: A window with its options on the bottom frame, right-aligned.
NotesWindow(Window):
    title: "Notes"

    OptionStrip:
        id: options
        target: root
        room: max(0, parent.width - 6)
        width: self.used_width
        height: 1
        anchors:
            right: 3
            bottom: 0
```

項目是 `OptionItem`，其標籤是可呼叫物件，所以要從手寫的那一半、在建構函式之後給定：`self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`。

## 在 Python 中

<!-- shot: 40x9 -->
```python
from navkit.commands import Command
from navkit.reactive import bind, reactive
from navml.widgets.option_strip import OptionItem, OptionStrip
from navml.widgets.window import Window


class ToggleWrap(Command):
    title = "Wrap lines"


class ToggleHidden(Command):
    title = "Show hidden characters"


class Notes(Window):
    keys = {"ctrl+w": ToggleWrap}

    wrap: bool = reactive(True)
    hidden: bool = reactive(False)

    def checks(self, command):
        if isinstance(command, ToggleWrap):
            return self.wrap
        if isinstance(command, ToggleHidden):
            return self.hidden
        return super().checks(command)

    async def on_toggle_wrap(self, command) -> bool:
        self.wrap = not self.wrap
        return True

    async def on_toggle_hidden(self, command) -> bool:
        self.hidden = not self.hidden
        return True


def example() -> Notes:
    notes = Notes(title="Notes", x=2, y=1, width=36, height=7)
    strip = OptionStrip(parent=notes)
    strip.target = notes
    strip.items = (
        OptionItem(ToggleWrap, lambda: "Wrap", tooltip=lambda: "Wrap long lines"),
        OptionItem(ToggleHidden, lambda: "Hidden", tooltip=lambda: "Show tabs and line ends"),
    )
    strip.room = bind(lambda s: max(0, s.parent.width - 6))
    strip.width = bind(lambda s: s.used_width)
    strip.height = 1
    strip.x = bind(lambda s: s.parent.width - s.width - 3)
    strip.y = bind(lambda s: s.parent.height - 1)
    return notes
```

選項列只繪製它的項目，項目之間什麼也不繪製，所以放在框線上時，框線本身的線條會透出來。它採用所在之處的色彩；程式庫的樣式表中沒有區分亮起項目與其餘項目的規則，所以請在它所在之處給它一條：

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W（視窗的按鍵）與點按 `[Wrap]` 會執行同一個命令，而選項列也依同一個回答亮起；不需要另外通知它。

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `items` | `()` | 各個 `OptionItem`，由左到右。只能整個取代，絕不就地修改。 |
| `target` | `None` | 這些是誰的選項：點按所執行的命令從哪個控制項開始，以及由誰的 `checks` 與 `enables` 回答。 |
| `room` | `0` | 可用的欄數；會超出它的項目不予顯示，從最後一個開始省略。 |
| `used_width` | 計算值 | 顯示的項目所佔的寬度，供 `width` 繫結。 |

一個 `OptionItem(command, label, lit=None, tooltip=None)`：

| 欄位 | 說明 |
|---|---|
| `command` | 點按所執行的命令，可以是類別或實例。 |
| `label` | 一個可呼叫物件，傳回方括號之間的文字；`""` 表示暫時不顯示該項目。 |
| `lit` | 一個可呼叫物件，取代命令的 `checks`：依某個值亮起，而不是依開關。 |
| `tooltip` | 一個可呼叫物件，說明該項目是什麼；繫結到其命令的按鍵會附加在後面。 |

`option_label(word, (unicode, nerd), glyphs)` 會挑選終端機字符層級能繪製的符號，否則使用文字。`::item` 部件接受 `:checked`（開啟）與 `:disabled`（其命令無法執行）這兩種狀態。

## 另請參閱

- [程式庫參考中的 `OptionStrip`](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md)，選項列通常位於它的框線上
- [事件、命令與按鍵](../05-events-commands-keys.md)，說明 `checks` 與 `enables`
