# 啟動 Navigator

命令是 `nav`：

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` 和 `RIGHT` 是兩個面板開啟時所在的目錄。只給一個時，兩個面板都在該處開啟；都不給時，兩個面板都在目前目錄開啟。兩者都可以是磁碟以外位置的位址，例如 `sftp://user@host/dir`、`ftp://host/`、`smb://host/share` 或 `s3://s3.amazonaws.com/bucket`；請參閱[磁碟以外的位置](drives.md)。

在命令列上給的選項只對該次工作階段有效。它優先於[設定](settings.md)，且絕不會寫回設定中。

## 檔案與位置

| 選項 | 作用 |
|---|---|
| `-e FILE`、`--edit FILE` | 啟動時在[編輯器](editor.md)中開啟該檔案。要開啟多個檔案時可重複給出。尚不存在的名稱會在儲存時建立 |
| `--config PATH` | 在 `~/.config/navigator/navigator.ini` 以外的另一個檔案中讀取和儲存設定 |
| `--database PATH` | 將歷程記錄和書籤保存在 `~/.local/state/navigator/navigator.db` 以外的另一個檔案中 |
| `--version` | 印出版本及所安裝的是哪一份 Navigator，然後結束 |

位於 `navigator.ini` 旁的檔案——[使用者選單與檔案關聯](user-menu.md)、按鍵繫結、調色盤——不會隨 `--config` 移動：它們留在 `~/.config/navigator` 中。

## 色彩與字元

| 選項 | 作用 |
|---|---|
| `--theme NAME` | 使用另一個配色 |
| `--list-themes` | 印出配色的名稱，然後結束 |
| `--palette dos` | 不論終端機自身的配色為何，都以 DOS Navigator 的 VGA 顯示卡呈現的方式顯示每種色彩 |
| `--palette terminal` | 將十六種色彩交給終端機自身的配色 |
| `--reprogram-palette` | 在 Navigator 執行期間將終端機的十六種色彩設為 DOS 的色彩，適用於無法以其他方式指定色彩的終端機 |
| `--colors DEPTH` | 終端機能顯示多少種色彩：`mono`、`8`、`16`、`256` 或 `truecolor`。`auto` 依據 `$COLORTERM` 和 `$TERM` 判斷 |
| `--glyphs SET` | 終端機的字型能繪製哪些字元：`ascii` 以 `+` 和 `-` 繪製框線，`unicode` 繪製方框，`nerd` 為 Nerd Font 在每個檔名旁加上圖示。`auto` 自行推測 |
| `--marks LOOK` | 核取方塊和選項按鈕的外觀：`dos` 是 `[X]` 和 `(•)`，`brackets` 是 `[✓]` 和 `(●)`，`boxes` 則沒有括號 |
| `--charset NAME` | 非 UTF-8 終端機的字元集，例如 `koi8-r`、`cp866` 或 `iso8859-2`。沒有此選項時使用地區設定的字元集 |
| `--graphics HOW` | 檢視器如何繪製圖片：`kitty`、`sixel`，或 `none` 以顯示其位元組。沒有此選項時會詢問終端機 |
| `--no-dim-modal` | 讓對話方塊後方的內容保持完整色彩，而非變淡；`--dim-modal` 則重新開啟此效果 |

[按鍵與色彩](customizing.md#顏色)有更多關於主題的說明。

## 語言與方向

| 選項 | 作用 |
|---|---|
| `--language CODE` | 標題和訊息的語言，例如 `lv`、`ru`、`ja` 或 `en`。沒有此選項時使用設定中的 *語言*，否則使用 `$LANG` |
| `--direction auto` | 當語言由右向左書寫時（例如希伯來文或阿拉伯文）鏡像顯示螢幕。沒有此選項時使用設定中的 *文字方向*，其初始值即為此項 |
| `--direction rtl` | 不論語言為何都鏡像顯示螢幕，使其由右向左閱讀 |
| `--direction ltr` | 絕不鏡像顯示螢幕 |
| `--bidi app` | Navigator 在送出由右向左的文字前自行排版。沒有此選項時會辨識終端機並選擇正確的方式 |
| `--bidi words` | 每個由右向左的單字都反轉後送出，適用於像 kitty 這樣會再把它轉回來的終端機 |

相同的選擇也在設定的[介面](settings.md#介面)頁面上。

## 發生問題時

| 選項 | 作用 |
|---|---|
| `--on-error dialog` | 未預期的錯誤會顯示一個包含詳細資訊的對話方塊，您可以繼續 |
| `--on-error crash` | 未預期的錯誤會結束 Navigator 並印出詳細資訊 |

無論哪一種，錯誤都會加入資料庫旁的 `errors.log`：位於 `~/.local/state/navigator`，或 `--database` 所指定的目錄中。設定的[系統](settings.md#系統)頁面有相同的選擇。

## 在 Navigator 內部

在 Navigator 自己的命令列上輸入 `nav` 不會啟動第二份：它會說明 Navigator 已在執行，並且 `Ctrl+O` 可回到它。
