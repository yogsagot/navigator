<!-- source: 224a1c60d88c -->
# 编程指南

每篇指南文字简短，代码为主。第一次阅读时请按顺序读：每篇都建立在前面几篇的基础上。文中的名称链接到[库参考](../../reference/README.md)。

## navkit：应用程序核心

1. [概述](01-overview.md) -- 三个层次、仓库、第一个应用程序
2. [事件循环](02-event-loop.md) -- 一个 asyncio 循环、批次、副作用、帧、任务和线程
3. [控件](03-widgets.md) -- 几何、绘制、焦点、输入、控件树及其生命周期
4. [响应式值](04-reactive.md) -- `reactive`、`computed`、`effect` 和绑定
5. [事件、命令和按键](05-events-commands-keys.md) -- 发出事件、命令、按键表、按键栏
6. [样式表](06-stylesheets.md) -- `.nss`、层叠、部件和样式属性

## navml：标记语言和控件库

7. [`.nml` 语言](07-nml-syntax.md) -- 从头到尾读一个文档
8. [组件](08-components.md) -- 标记和 Python 两半、`navml build`、混入类
9. [对话框和控件](09-dialogs-and-controls.md) -- 构建对话框、运行它、读取它的回答
10. [窗口和菜单](10-windows-and-menus.md) -- 桌面、窗口、菜单栏、上下文菜单
11. [从 Python 使用控件](11-widgets-from-python.md) -- 在代码中创建、修改、绑定、移除和关闭
12. [数据库](12-database.md) -- 模型、查询和模型文档
13. [翻译与从右到左的文本](13-i18n.md) -- `tr`、翻译目录、以 bidi 安全的方式绘制文本

[控件展示厅](widgets/README.md)为每个共用控件提供一页：一张图片、标记、用 Python 写的同一内容，以及它的属性和按键。

## Navigator：文件管理器

14. [Navigator 的内部](14-navigator-app.md) -- 应用程序、面板、命令、设置、文件操作、驱动器
15. [编写插件](15-plugins.md) -- 从 `plugin.toml` 到注册好的命令，一个完整的插件
16. [测试](16-testing.md) -- 以无界面方式运行应用程序并对其进行断言
17. [扩展编辑器和查看器](17-editor-extensions.md) -- 编辑器扩展及其标注、作用于编辑器的命令、文本旁边的窗格、像 F3 那样渲染
