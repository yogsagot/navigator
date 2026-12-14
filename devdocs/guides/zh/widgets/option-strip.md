<!-- source: 0c7682ce2495 -->
# OptionStrip

一排窗口选项，每个选项都是方括号中的一个简短标签，开启时高亮，点击即可切换，就像编辑器和查看器底部边框上的那样：`═[↩]═[¶]═`。每个选项都是一条命令：是否高亮由该命令的 `checks` 回答决定，是否变灰由其 `enables` 决定，所以选项条和菜单永远不会不一致。

![一个底部边框上带选项条的窗口，Wrap 高亮，Hidden 未高亮](../../en/widgets/shots/option-strip.svg)

## 在标记中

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

选项是 `OptionItem`，其标签是可调用对象，所以要在构造函数之后从手写的一半中给出：`self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`。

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

选项条只绘制它的选项，选项之间什么也不绘制，所以放在边框上时，边框自己的线会透出来。它采用所在位置的颜色；库的样式表中没有区分高亮选项和其余选项的规则，所以要在它所在的位置给它一条：

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W（窗口的按键）和点击 `[Wrap]` 运行同一条命令，选项条根据同一个回答高亮；不需要任何东西去通知它。

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `items` | `()` | 从左到右的 `OptionItem`。只能替换，从不就地修改。 |
| `target` | `None` | 这些选项属于谁：点击的命令从哪个控件开始，以及由谁的 `checks` 和 `enables` 回答。 |
| `room` | `0` | 可用的列数；会超出它的选项被略去，从最后一个开始。 |
| `used_width` | 计算值 | 显示的选项占用的宽度，供 `width` 绑定。 |

一个 `OptionItem(command, label, lit=None, tooltip=None)`：

| 字段 | 说明 |
|---|---|
| `command` | 点击时运行的命令，可以是类或实例。 |
| `label` | 给出方括号之间文本的可调用对象；`""` 表示暂时略去该选项。 |
| `lit` | 覆盖命令的 `checks` 的可调用对象：按某个值高亮，而不是按开关。 |
| `tooltip` | 给出该选项是什么的可调用对象；绑定到其命令的按键会加在后面。 |

`option_label(word, (unicode, nerd), glyphs)` 挑选终端的字形级别能绘制的符号，否则使用该单词。`::item` 部件接受状态 `:checked`（开启）和 `:disabled`（其命令无法运行）。

## 另请参阅

- [库参考中的 `OptionStrip`](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md)，选项条通常位于它的边框上
- [事件、命令和按键](../05-events-commands-keys.md)，关于 `checks` 和 `enables`
