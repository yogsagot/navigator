# Kubernetes

Kubernetes 外掛程式在面板中開啟您的 Pod 中各容器內的檔案，就像 Navigator 開啟 Docker 容器內的檔案一樣：瀏覽、檢視和編輯它們，並用 `F5` 將檔案複製進去或複製出來。它也能在容器中開啟一個 shell。它的每一步都會執行 `kubectl`，因此必須安裝 `kubectl` 並為您的叢集設定好（`kubectl get pods` 能正常執行）。

## 開啟 Pod

`工具 > 連結 > Kubernetes Pod...`（或 `Alt+F1`/`Alt+F2` 方塊中 *連結* 底下的 *Kubernetes Pod...*）會開啟一個連結管理員。在您已儲存的連結下方，它以 `namespace/pod/container` 的形式列出目前內容（context）的 Pod 中每個正在執行的容器；選擇一個，然後按 *連線*。`Ctrl+R` 重新讀取清單。*新增* 將所選的那個保存為一個連結。

從命令列：`nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path`，或用 `nav k8s:///default/` 開啟目前內容的 `default` 命名空間。

## 顯示的內容

前三層屬於叢集：

| 位置 | 列出的項目 |
|---|---|
| 根 | 內容的命名空間 |
| 命名空間 | 其中的 Pod，每個都附有啟動時間。未執行的 Pod 也會列出，進入它時會說明原因 |
| Pod | 其中的容器 |
| 容器 | 其中的檔案，從 `/` 開始 |

在容器內，一切都與在 Docker 容器中一樣：檢視、編輯、複製進出、建立目錄、重新命名、刪除、屬性、連結。命名空間、Pod 和容器本身無法在這裡變更，檔案也不能一步從一個容器移動到另一個容器（而是先複製，再刪除原始檔案）。

容器需要有 shell（`sh`）和常用工具（`ls`、`stat`、`cat`）才能讀取其檔案。distroless 容器（只含應用程式本身、不含發行版的映像檔）中這些都沒有，Navigator 會說明這一點。

## 在容器中開啟 shell

`工具 > 遠端 Shell > Kubernetes Pod...` 在同一個連結管理員中選擇一個容器，並在那裡所選的目錄中開啟一個 shell（`kubectl exec -it`）；容器中有 `bash` 時會使用它。離開 shell 時視窗會關閉；如果是 `kubectl` 本身失敗，視窗會保留，讓您能閱讀原因。

## 內容（context）

內容（context）就是位址中的主機部分：`k8s://prod/...` 使用 `kubectl` 的內容 `prod`，空的（`k8s:///...`）則使用目前內容。含有冒號或斜線的內容名稱（例如 EKS 叢集的內容名稱）在位址中以編碼形式書寫。
