# Kubernetes

Kubernetes 插件在面板中打开您的 Pod 中各容器内的文件，就像 Navigator 打开 Docker 容器内的文件一样：浏览、查看和编辑它们，并用 `F5` 把文件复制进去或复制出来。它还能在容器中打开一个 shell。它的每一步都运行 `kubectl`，因此必须安装 `kubectl` 并为您的集群配置好（`kubectl get pods` 能正常运行）。

## 打开 Pod

`工具 > 链接 > Kubernetes Pod...`（或 `Alt+F1`/`Alt+F2` 框中 *链接* 下的 *Kubernetes Pod...*）会打开一个链接管理器。在您已保存的链接下方，它以 `namespace/pod/container` 的形式列出当前上下文的 Pod 中每个正在运行的容器；选择一个，然后按 *连接*。`Ctrl+R` 重新读取列表。*新建* 把所选的那个保存为一个链接。

从命令行：`nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path`，或用 `nav k8s:///default/` 打开当前上下文的 `default` 命名空间。

## 显示的内容

前三层属于集群：

| 位置 | 列出的内容 |
|---|---|
| 根 | 上下文的命名空间 |
| 命名空间 | 其中的 Pod，每个都带有启动时间。未运行的 Pod 也会列出，进入它时会说明原因 |
| Pod | 其中的容器 |
| 容器 | 其中的文件，从 `/` 开始 |

在容器内，一切都与在 Docker 容器中一样：查看、编辑、复制进出、创建目录、重命名、删除、属性、链接。命名空间、Pod 和容器本身无法在这里更改，文件也不能一步从一个容器移动到另一个容器（而是先复制，再删除原文件）。

容器需要有 shell（`sh`）和常用工具（`ls`、`stat`、`cat`）才能读取其文件。distroless 容器（只含应用程序本身、不含发行版的镜像）中这些都没有，Navigator 会说明这一点。

## 在容器中打开 shell

`工具 > 远程 Shell > Kubernetes Pod...` 在同一个链接管理器中选择一个容器，并在那里所选的目录中打开一个 shell（`kubectl exec -it`）；容器中有 `bash` 时使用它。退出 shell 时窗口关闭；如果是 `kubectl` 本身失败，窗口会保留，以便您阅读原因。

## 上下文

上下文就是地址中的主机部分：`k8s://prod/...` 使用 `kubectl` 的上下文 `prod`，空的（`k8s:///...`）则使用当前上下文。含有冒号或斜杠的上下文名称（例如 EKS 集群的上下文）在地址中以编码形式书写。
