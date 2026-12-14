<!-- source: 89d12b181222 -->
# 控件展示厅

navkit 和 navml 共用的每个控件各占一页：它的外观、如何在 `.nml` 中声明、如何在 Python 中构建，以及它的属性、事件和按键。图片由 `tools/widget_shots.py` 按每页自己的 Python 示例、以 Navigator 的默认主题绘制。

请先阅读[对话框和控件](../09-dialogs-and-controls.md)和[从 Python 使用控件](../11-widgets-from-python.md)，了解这些控件如何组合在一起。

## 文本和按钮

- [StaticText](static-text.md) -- 永远不获得焦点的文本，可以换行，也可以不换行
- [Label](label.md) -- 一个标题，其标出的字母让另一个控件获得焦点
- [Button](button.md) -- 按钮：一条命令，或一次要处理的点击
- [ButtonRow](button-row.md) -- 对话框自己的按钮，在一行中居中

## 输入

- [InputLine](input-line.md) -- 一行可编辑的文本
- [Field](field.md) -- 标题、输入行和历史按钮排成一行
- [MaskedLine](masked-line.md) -- 只接受其掩码所允许内容的输入行
- [MaskedField](masked-field.md) -- 带标题的掩码输入行
- [HexLine](hex-line.md) -- 以十六进制输入的字节

## 选择

- [CheckBoxes](check-boxes.md) -- 若干开/关开关，一个由位组成的值
- [RadioButtons](radio-buttons.md) -- 多选一
- [ChoiceLine](choice-line.md) -- 多选一，显示在一行中
- [ChoiceField](choice-field.md) -- 带标题的选择行
- [DropDown](drop-down.md) -- 在一行下方展开的列表
- [ColorSelector](color-selector.md) -- 从十六种颜色中选出的前景色和背景色

## 列表和树

- [ListViewer](list-viewer.md) -- 带光标的滚动列表
- [TreeView](tree-view.md) -- 可以展开和折叠分支的树
- [HistoryList](history-list.md) -- 以前输入过的行，以及背后的 `History`
- [FileList](file-list.md) -- 一个目录中的文件，供文件对话框使用
- [FileDialog](file-dialog.md) -- 打开或保存文件

## 日期和时间

- [DateField](date-field.md) -- 按各部分输入的日期，带日历按钮
- [DateButton](date-button.md) -- 展开日历的按钮，以及其中的 `Calendar`
- [TimeField](time-field.md) -- 按各部分输入的时间，带选择器按钮
- [TimeButton](time-button.md) -- 展开时间选择器的按钮

## 对话框和分组

- [Modal](modal.md) -- 在关闭前一直占有键盘的带边框的框
- [Dialog](dialog.md) -- 带一排按钮并给出回答的模态框
- [GroupBox](group-box.md) -- 围住相关控件、带标题的边框
- [ScrollBar](scroll-bar.md) -- 带箭头和滑块的滚动条
- [TabView](tab-view.md) -- 标签页后面的页面，以及作为其中一页的 `TabPage`
- [TabStrip](tab-strip.md) -- 单独的一排标签页

## 布局

- [HorizontalLayout](horizontal-layout.md) -- 子控件并排
- [VerticalLayout](vertical-layout.md) -- 子控件上下排列
- [GridLayout](grid-layout.md) -- 子控件按行和列排列
- [DockLayout](dock-layout.md) -- 子控件停靠在各边，一个填满其余部分
- [StackLayout](stack-layout.md) -- 子控件相互叠放，只显示一个
- [Spacer](spacer.md) -- 由布局拉伸的空白

## 窗口

- [Desktop](desktop.md) -- 窗口所在的层
- [Window](window.md) -- 可以移动、调整大小和缩放的带边框窗口
- [WindowList](window-list.md) -- 以列表形式显示的打开的窗口
- [WindowStrip](window-strip.md) -- 以一排标签页形式显示的打开的窗口
- [WindowManagerDialog](window-manager-dialog.md) -- 列出、切换和关闭窗口的对话框

## 菜单

- [MenuBar](menu-bar.md) -- 一排菜单，以及 `SubMenu`、`MenuItem` 和 `MenuLine`
- [MenuBox](menu-box.md) -- 菜单展开的框
- [PopupMenu](popup-menu.md) -- 可在任何位置显示、回答所选菜单项的菜单
- [ContextMenu](context-menu.md) -- 右键菜单

## 反馈和时间

- [ProgressBar](progress-bar.md) -- 一项工作完成了多少
- [Spinner](spinner.md) -- 正在进行、长度未知的工作
- [Toast](toast.md) -- 自行消失的简短消息
- [Timer](timer.md) -- 每隔一段时间触发一次，在标记中声明
- [OptionStrip](option-strip.md) -- 沿边框排列的开关

## 构建你自己的控件

- [Control](control.md) -- 对话框的键盘可以到达的每个控件的基类
- [Cluster](cluster.md) -- 复选框和单选按钮的基类
- [Widget](widget.md) -- navkit 中屏幕上一切事物的基类
- [Tooltip](tooltip.md) -- 显示在控件上方的提示
