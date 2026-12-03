# 在 Navigator 中複製和貼上

在終端機程式裡複製和貼上，並不像看起來那麼簡單。Navigator 沒有自己的視窗，因此無法像圖形編輯器那樣直接與桌面的剪貼簿溝通。
它有兩種方式可以觸及剪貼簿：

- **電腦上安裝的小型剪貼簿工具**（X11 上的 `xclip` 或 `xsel`，Wayland 上的 `wl-clipboard`）。
  Navigator 把文字交給該工具，由工具放到剪貼簿上。這是可靠的方式。
- **您的終端機。** Navigator 可以請終端機把文字放到剪貼簿上，或把剪貼簿內容讀回來。有些終端機會照做，有些會先詢問您，
  有些則完全忽略這個要求。

此外，終端機會為自己保留一些按鍵，因此在某個終端機中能複製的按鍵，在另一個終端機中可能永遠到不了 Navigator。
本指南說明在哪裡什麼能用，以及如何設定才能一切順利運作。

## 快速入門

1. **安裝剪貼簿工具。** 先查出您執行的是哪一種桌面工作階段：

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   然後安裝對應的工具：

   | 工作階段   | Debian、Ubuntu、Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` 和 `xclip` 一樣好用；兩者只需要其中一個。

2. **在編輯器中使用 Ctrl+C、Ctrl+X 和 Ctrl+V。** 到目前為止測試過的每個終端機都能使用。

3. **如果您使用 Ghostty**，請在 `~/.config/ghostty/config`（或 `config.ghostty`）中加入以下幾行，然後重新啟動 Ghostty：

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

大多數人只需要這些。本指南其餘部分是背後的細節。透過 ssh 在伺服器上執行 Navigator？
請參閱[透過 ssh 在遠端伺服器上](#透過-ssh-在遠端伺服器上)。

## 按鍵

按鍵取決於您在 Navigator 中所在的位置。

### 在編輯器中（F4）

| 要                                         | 按                                  |
|--------------------------------------------|-------------------------------------|
| 複製                                       | **Ctrl+C**、Ctrl+Ins 或 Ctrl+Alt+C  |
| 剪下                                       | **Ctrl+X**、Shift+Del 或 Ctrl+Alt+X |
| 貼上                                       | **Ctrl+V**、Shift+Ins 或 Ctrl+Alt+V |
| 刪除標記的區塊而不複製                     | Ctrl+Del                            |

這四項也都位於 **編輯器** 選單的最上方（編輯器作用中時，該選單在選單列上）。

複製和剪下作用於標記的區塊。若要標記區塊，請在移動游標時按住 Shift，或用滑鼠拖曳。

之所以有三組按鍵，是因為沒有一組能在所有地方都使用：

- **Ctrl+Ins / Shift+Del / Shift+Ins** 是 DOS Navigator 原本的按鍵。有些終端機會為自己保留 Ctrl+Ins 和 Shift+Ins
  （請參閱[終端機注意事項](#終端機注意事項)）。
- **Ctrl+C / Ctrl+X / Ctrl+V** 是其他所有程式都使用的按鍵。
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** 是備用的一組，以防終端機或桌面占用了另外兩組。

> **從 DOS Navigator 轉過來？** 它的編輯器把 Ctrl+C、Ctrl+X 和 Ctrl+V 用於向下翻頁、游標下移和插入/覆寫切換
> （WordStar 按鍵）。Navigator 則改用它們操作剪貼簿。PgDn、Down 和 Ins 仍然執行那些工作。其他 WordStar 按鍵
> （Ctrl+K…、Ctrl+Q…、Ctrl+E、Ctrl+S 等）預設也沒有繫結；從 *選項 > 組態 > 按鍵繫結 > 載入* 載入
> `keybindings_wordstar.ini` 即可找回它們，或載入 `keybindings_dn151.ini`，連 DN 的 Ctrl+C/X/V 也一併找回。

### 在對話方塊的輸入列和命令列中

| 要    | 按                                                                                                   |
|-------|------------------------------------------------------------------------------------------------------|
| 複製  | Ctrl+Ins：複製選取範圍；沒有選取任何內容時複製整行。Ctrl+C 複製選取範圍。                             |
| 剪下  | Shift+Del                                                                                            |
| 貼上  | Shift+Ins 或 Ctrl+V                                                                                  |

若要選取一行中的文字，請按住 Shift 並移動游標，或用滑鼠拖曳。

在面板下方的命令列上，**Ctrl+E 和 Ctrl+X 在命令歷程記錄中往前和往後移動**，因此 Ctrl+X 在那裡不會剪下。

### 在主控台中（Ctrl+O）

用滑鼠拖曳來選取文字，或按兩下一個字。然後：

| 要    | 按                                                                      |
|-------|-------------------------------------------------------------------------|
| 複製  | Ctrl+Ins，或沒有程式在執行時按 Ctrl+C                                    |
| 貼上  | 終端機自己的貼上鍵（通常是 Ctrl+Shift+V），或按一下滑鼠中鍵             |

當主控台中有程式在執行時，Ctrl+C 會送給該程式（通常是要停止它），正如您所預期。您貼上的文字也會送給執行中的程式。

### 其他複製方式

- **計算機**：*複製* 按鈕（Classic）以及 *計算機 > 複製*（每種外觀都有）會把結果放到剪貼簿上。
- **螢幕擷取器**（Alt+Shift+Ins）：用方向鍵和 Shift+方向鍵移動區域並調整大小，然後按 Enter 把螢幕的這一部分當作文字複製
  ——或用滑鼠拖曳出區域，放開時即複製。按 Esc 或按一下右鍵則不複製直接離開。
- **欄加總**（在編輯器中按 Alt+Ins，需開啟垂直區塊）：把標記欄中的數字加總，並把總和放到剪貼簿上。

## 滑鼠與主要選取區

在 Linux 上其實有兩個剪貼簿：

- **剪貼簿**，由「複製」填入，由「貼上」讀取；
- **主要選取區**，只要選取文字就會填入，用滑鼠中鍵貼上。

Navigator 遵循同樣的慣例。當您在編輯器、主控台或輸入列中拖曳選取文字時，它就成為主要選取區，**按一下滑鼠中鍵**
會貼上主要選取區。**按兩下**會選取一個字。

由於 Navigator 自己使用滑鼠，Navigator 執行期間無法使用終端機本身的滑鼠選取功能。若仍要使用它（以終端機的方式選取文字，
或開啟其右鍵選單），請在拖曳或按一下時**按住 Shift**。這在大多數終端機中都有效。

## 終端機自己的貼上

您的終端機有自己的貼上鍵，通常是 **Ctrl+Shift+V**，選單中也有「貼上」項目。這種貼上由終端機完成：它把桌面剪貼簿的內容
輸入到 Navigator 中，就像您親手打的一樣。無論 Navigator 如何設定、是否安裝了剪貼簿工具，它都能運作。

這就是為什麼貼上從其他程式複製的文字可以正常運作，而從 Navigator *往外* 複製卻不行：前一個方向是終端機的工作，
後一個方向是 Navigator 的工作。

## 「使用系統剪貼簿」設定

**選項 > 組態 > 系統設定 > 使用系統剪貼簿**

- **開啟**（預設）：「複製」把文字放到桌面的剪貼簿上，讓其他程式可以貼上；「貼上」讀取桌面的剪貼簿。
- **關閉**：Navigator 保有一個自己的私人剪貼簿，就像 DOS Navigator 一樣。您複製的任何內容都不會離開 Navigator。
  終端機自己的貼上（Ctrl+Shift+V）仍會帶入桌面剪貼簿中的內容。

無論這項如何設定，Navigator 都會保留您最後一次複製內容的副本。

## 終端機注意事項

有些終端機會在 Navigator 看到按鍵之前就為自己保留它們，而且它們在是否允許程式使用剪貼簿這點上各不相同。

| 終端機                                    | 為自己保留                                    | 讓 Navigator 使用剪貼簿          | 該怎麼做                                 |
|-------------------------------------------|-----------------------------------------------|----------------------------------|------------------------------------------|
| **Ghostty**                               | Ctrl+Ins、Shift+Ins、Shift+PgUp/PgDn/Home/End | 複製：是。貼上：先詢問您         | 解除這些按鍵的繫結（見下文）             |
| **xfce4-terminal、GNOME Terminal、Tilix** | Ctrl+Ins、Shift+Ins（無法變更）               | 否                               | 安裝剪貼簿工具；使用 Ctrl+C/X/V          |
| **PyCharm 及其他 JetBrains 終端機**       | –                                             | 否                               | 安裝剪貼簿工具                           |

### Ghostty

Ghostty 預設用 **Ctrl+Ins** 複製它自己的選取範圍，用 **Shift+Ins** 貼上主要選取區，因此這些按鍵永遠到不了 Navigator。
它也用 Shift+PgUp、Shift+PgDn、Shift+Home 和 Shift+End 捲動，而編輯器需要這些按鍵來標記文字。請把以下內容加到
Ghostty 的設定檔，然後重新啟動 Ghostty（關閉所有視窗；開新分頁並不夠）：

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

在 Ghostty 本身中，您仍然可以用 Ctrl+Shift+C 和 Ctrl+Shift+V 複製和貼上。

Ghostty 在程式*讀取*剪貼簿之前會先徵求許可。如果您沒有安裝剪貼簿工具，Navigator 不會等待您的回答，而是改為貼上它自己
最後一次複製的內容。若要讓 Navigator 不經詢問即可讀取剪貼簿，請加入：

```
clipboard-read = allow
```

若要查看 Ghostty 繫結了哪些按鍵，請執行 `ghostty +list-keybinds --default`。

### xfce4-terminal、GNOME Terminal、Tilix

這些終端機都建構在同一個程式庫（VTE）之上，它會自行處理 **Ctrl+Ins**（複製）和 **Shift+Ins**（貼上主要選取區）。
沒有任何設定可以把這些按鍵還給程式，因此請改用 **Ctrl+C / Ctrl+X / Ctrl+V**（或 Ctrl+Alt+C / X / V）。

它們也會忽略程式使用剪貼簿的要求，因此要從 Navigator 往外複製，**必須安裝剪貼簿工具**。

在 **xfce4-terminal** 中，還請開啟 *Edit > Preferences > Advanced*，並開啟 **Disable all menu access keys** 和
**Disable menu shortcut key**。否則終端機會在 Alt+E、Alt+F、Alt+V、Alt+T、Alt+B、Alt+H 和 F10 上開啟它自己的選單，
而這些按鍵 Navigator 都要用。這與剪貼簿無關，但卻是您接下來會遇到的問題。

### PyCharm 及其他 JetBrains IDE

內建終端機會忽略程式使用剪貼簿的要求，因此請安裝剪貼簿工具。關閉 *使用系統剪貼簿* 時，在 Navigator 內部複製和貼上
不需要剪貼簿工具也能運作。

## 沒有剪貼簿工具時

即使沒有安裝剪貼簿工具，Navigator 仍可運作：

- **在 Navigator 內部**複製和貼上可以運作。當無法讀取桌面的剪貼簿時，Navigator 會貼上它自己最後一次複製的內容。
  第一次發生這種情況時，會出現一則訊息建議安裝剪貼簿工具。
- **從 Navigator 往外**複製到其他程式，只有在終端機接受該要求時才能運作（Ghostty 接受；xfce4-terminal、
  GNOME Terminal 和 PyCharm 不接受）。
- 從其他程式**貼上到 Navigator**，用終端機自己的貼上鍵（Ctrl+Shift+V）一定能運作。

問題在於，這時 Navigator 的「貼上」貼上的可能是*您最後一次在 Navigator 中複製的內容*，而不是您之後在其他程式中複製的內容。

## 透過 ssh 在遠端伺服器上

當您透過 ssh 在另一台電腦上執行 Navigator 時，Navigator 是在*那裡*執行，但您想要的剪貼簿卻在*您自己*的電腦上。
伺服器上的剪貼簿工具本身無濟於事：伺服器沒有桌面，所以那裡的 `xclip` 無處可放文字。有三種方式可以跨越這個鴻溝，
而且可以同時使用不只一種。

**在 Navigator 內部複製和貼上一定能運作**，不論您做了什麼設定。當無法觸及您電腦上的剪貼簿時，Navigator 會貼上它自己
最後一次複製的內容。

### 貼上進來：終端機的貼上鍵

終端機自己的貼上（通常是 **Ctrl+Shift+V**，或其選單）會把本機剪貼簿的內容輸入到 ssh 工作階段中。它不需要任何設定，
是從您的電腦帶入文字最快的方式，因為不必再往回擷取任何東西。只有貼上您在 Navigator 內部複製的文字時，才需要 Navigator
自己的貼上鍵。

### 複製出去：終端機（OSC 52）

Navigator 會請您的本機終端機把複製的文字放到您的剪貼簿上，使用的是一種稱為 OSC 52 的終端機功能。這個要求會像其他
輸出一樣沿著 ssh 連線傳下去，因此伺服器上不需要任何東西。能否運作取決於您的**本機**終端機：

| 終端機                                    | 複製出去                                         |
|-------------------------------------------|--------------------------------------------------|
| Ghostty、WezTerm、foot                    | 可以                                             |
| kitty                                     | 可以（`clipboard_control` 必須允許 `write-clipboard`，預設即是如此） |
| Alacritty                                 | 可以（`[terminal]` 中的 `osc52` 不得為 `Disabled`） |
| xfce4-terminal、GNOME Terminal、Tilix     | 不支援；請使用 X11 轉送（見下文）                |
| PyCharm 及其他 JetBrains 終端機           | 不支援                                           |

若要在不使用 Navigator 的情況下測試您的終端機，請在伺服器上執行以下命令，然後在您的電腦上貼上：

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

如果貼出了 `hello`，那麼從 Navigator 往外複製也能運作。如果沒有，表示您的終端機會忽略 OSC 52。

OSC 52 也可以*讀取*剪貼簿，但大多數終端機會拒絕或先詢問您，因此要貼上進來，請使用終端機的貼上鍵。

### 雙向：X11 轉送

ssh 可以把 X11 連線從伺服器帶回您的電腦。這樣伺服器就會得到一個通往您桌面的 `DISPLAY`，而伺服器上 Navigator 的剪貼簿
工具就能觸及**您的**剪貼簿，無論複製或貼上皆可，不論您的終端機支援什麼。

您需要：

- **在您的電腦上**：一個 X 伺服器。任何 X11 桌面都有；在 Wayland 上，XWayland 就能勝任，並且會與 Wayland 程式共用剪貼簿。
- **在伺服器上**：`xclip`（或 `xsel`）和 `xauth`（`sudo apt install xclip xauth`，或 `sudo dnf install xclip
  xorg-x11-xauth`），以及 `/etc/ssh/sshd_config` 中的 `X11Forwarding yes`，大多數發行版本已經這樣設定。
  可用 `sudo sshd -T | grep -i x11forwarding` 檢查。

然後用 **`-Y`** 連線：

```sh
ssh -Y user@server
```

第一次時，您可能會看到 `/usr/bin/xauth: file /home/user/.Xauthority does not exist`。這無害：`xauth` 會建立該檔案，
訊息不會再出現。若要確認它能運作：

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

從同一個工作階段啟動 Navigator，並開啟 *使用系統剪貼簿*。若要每次連線到該伺服器時都轉送 X11，請在您電腦上的
`~/.ssh/config` 中加入：

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

須知事項：

- **安全性。** `-Y` 讓伺服器信任您的 X 工作階段：連線期間，伺服器上的程式或任何在那裡擁有 root 權限的人，都能讀取您的
  按鍵輸入、螢幕和剪貼簿。只對您信任的伺服器使用。單純的 `-X` 會限制伺服器，但這種限制也可能讓 `xclip` 無法讀取您的
  剪貼簿，因此貼上可能無法運作。
- **貼上會有短暫延遲。** Navigator 每次貼上都會在伺服器上啟動 `xclip`，由它透過網路擷取您的剪貼簿。經由網際網路，
  延遲幾百毫秒是正常的。終端機的貼上鍵可以避免這一來一回。如果擷取超過 2 秒，Navigator 就會放棄，改為貼上它自己
  最後一次複製的內容。
- **中斷連線時，複製的內容可能會消失。** `xclip` 是從伺服器持續提供複製的文字，因此如果登出後還需要它，請在登出前把它
  貼到您電腦上的某處。

### 在 tmux 或 screen 中

在 **tmux** 中，請在 `~/.tmux.conf` 中加入以下內容，讓 tmux 把 OSC 52 複製要求轉交給您的終端機：

```
set -g set-clipboard on
```

只要 tmux 工作階段是從啟用轉送的 ssh 工作階段啟動的，X11 轉送在 tmux 中就能運作。較早建立的工作階段，或從新連線重新
附加的工作階段，會保留舊的 `DISPLAY`。請在那裡用新值執行 `export DISPLAY=...`，或在新的 tmux 視窗中啟動 Navigator。

如果某個終端機在您複製時印出亂碼，可以用 `NAVKIT_CLIPBOARD=off nav` 啟動 Navigator，關閉經由終端機的途徑。

## 疑難排解

**複製沒有作用，或文字沒有到達其他程式。**
沒有安裝剪貼簿工具，而且您的終端機忽略了 Navigator 的要求。請安裝 `xclip` 或 `wl-clipboard`
（請參閱[快速入門](#快速入門)）。

**貼上的是舊文字，而不是我剛在其他程式中複製的內容。**
Navigator 無法讀取桌面的剪貼簿，因此使用了它自己最後一次複製的內容。請安裝剪貼簿工具。在 Ghostty 中，也可以設定
`clipboard-read = allow`。在此之前，請使用終端機的貼上鍵（Ctrl+Shift+V）。

**Shift+Ins 貼上的內容與 Ctrl+V 不同。**
您的終端機攔截了 Shift+Ins，貼上的是*主要選取區*（您在任何地方最後反白的文字），而不是剪貼簿。在 Ghostty 中，
請依上文所示解除其繫結。在 xfce4-terminal 和 GNOME Terminal 中，請使用 Ctrl+V。

**某個按鍵完全沒有作用。**
您的終端機或桌面可能保留了該按鍵。在 Navigator 的原始碼工作目錄中，您可以查看實際送達的內容：

```sh
./venv/bin/python tools/keyprobe.py
```

按下該按鍵。如果沒有印出任何內容，表示終端機保留了它。按 `q` 兩次結束。請改用上面列出的其他按鍵，或自行繫結
（下一節）。

**透過 ssh 時，複製的文字始終沒有到達我的電腦。**
伺服器沒有桌面，而您的本機終端機忽略 OSC 52。請使用 X11 轉送（`ssh -Y`），或支援 OSC 52 的終端機；請參閱
[透過 ssh 在遠端伺服器上](#透過-ssh-在遠端伺服器上)。

**透過 ssh 時，貼上要等一下。**
使用 X11 轉送時，每次貼上都會透過網路擷取您的剪貼簿。對於來自您電腦的文字，請使用終端機的貼上鍵（Ctrl+Shift+V）；
它不需要一來一回。

**在某個終端機中能用，在另一個中卻不行。**
這是預料中的事。請在[終端機注意事項](#終端機注意事項)中查看該終端機。

## 變更按鍵

每個按鍵都可以在 **選項 > 組態 > 按鍵繫結** 中，或在 `~/.config/navigator/keybindings.ini` 中自行變更。
一個命令可以有數個按鍵，以逗號分隔：

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

在同一個地方，一個按鍵只能屬於一個命令。若要在編輯器中把 Ctrl+C 給別的命令使用，請先把它從 `clipboard_copy` 中移除。

Navigator 第一次啟動時會寫入包含所有預設值的檔案，之後保留檔案中所寫的內容。如果您的檔案比預設值的某次變更還舊，
它會保留您原來的按鍵。請在「按鍵繫結」對話方塊中選擇該命令，然後按 **預設** 取得新的按鍵。
