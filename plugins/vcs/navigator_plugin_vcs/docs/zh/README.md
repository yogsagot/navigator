# 版本控制

版本控制插件在面板中为 Mercurial、Subversion 和 Jujutsu 工作副本标记文件，就像 git 插件为 git 所做的那样。在工作副本的目录中，每个已改动的条目在名称后带有一个字母，颜色取自 `选项 > 颜色` 中的 *VCS* 各项：

| 字母 | 含义 |
|---|---|
| `M` | 已修改 |
| `A` | 已添加 |
| `D` | 已删除，或磁盘上缺失 |
| `R` | 已重命名，或已被替换 |
| `U` | 处于冲突中 |
| `?` | 未跟踪（Mercurial 和 Subversion；Jujutsu 跟踪每个文件） |
| `!` | 已忽略，在设置中要求显示时 |

目录取其下所改动内容中最强的字母，因此您可以从顶层一路向下追踪某个改动。

这些字母是在面板读取其目录时，在后台运行 `hg status`、`svn status` 或 `jj diff --summary` 读取的：面板不会等待它们，它们会稍后出现。每当面板重新读取时（`Ctrl+R`、复制之后、保存文件时），它们也会重新读取。不会向工作副本写入任何内容，也不会向服务器请求任何内容：Subversion 的状态仅来自工作副本本身。Jujutsu 会先记录工作副本的改动，每个 `jj` 命令都是如此。

每种类型的命令都必须已安装（`hg`、`svn`、`jj`）；没有它，该类型的工作副本就不显示任何字母。

## Jujutsu 与 git 并用

用 `jj git init --colocate` 创建的 Jujutsu 仓库同时也是 git 仓库，git 插件的字母会在其中显示。插件把这样的仓库交给 git，除非设置了 *colocated_jj*，此时 Jujutsu 的字母也会显示，位于 git 字母的左侧。

## 设置

在 `navigator.ini` 的 `[plugin_vcs]` 下：

| 设置 | 作用 |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | 分别开启或关闭每种类型（初始全部开启） |
| `colocated_jj` | 在同时也是 git 仓库的仓库中显示 Jujutsu 的字母（初始关闭） |
| `show_ignored` | 用 `!` 标记已忽略的文件（初始关闭：在大型工作副本中较慢） |
