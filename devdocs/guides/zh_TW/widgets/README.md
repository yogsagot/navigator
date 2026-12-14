<!-- source: 89d12b181222 -->
# 控制項展示

navkit 與 navml 共用的每一個控制項，各佔一頁：它的外觀、如何在 `.nml` 中宣告、如何在 Python 中建立，以及它的屬性、事件與按鍵。圖片由 `tools/widget_shots.py` 依各頁自己的 Python 範例，以 Navigator 的預設主題繪製。

請先閱讀[對話方塊與控制項](../09-dialogs-and-controls.md)與[從 Python 使用控制項](../11-widgets-from-python.md)，了解這些控制項如何組合在一起。

## 文字與按鈕

- [StaticText](static-text.md) -- 永遠不會取得焦點的文字，可自動換行或不換行
- [Label](label.md) -- 一個標題，其中標出的字母會把焦點交給另一個控制項
- [Button](button.md) -- 一個按鈕：一個命令，或一次要處理的點按
- [ButtonRow](button-row.md) -- 對話方塊自己的按鈕，在一列中置中

## 輸入

- [InputLine](input-line.md) -- 一行可編輯的文字
- [Field](field.md) -- 一列中的標題、輸入列與歷程記錄按鈕
- [MaskedLine](masked-line.md) -- 只接受遮罩所允許內容的輸入列
- [MaskedField](masked-field.md) -- 附有標題的遮罩輸入列
- [HexLine](hex-line.md) -- 以十六進位輸入的位元組

## 選擇

- [CheckBoxes](check-boxes.md) -- 數個開關，合成一個由位元組成的值
- [RadioButtons](radio-buttons.md) -- 從數個選項中選一個
- [ChoiceLine](choice-line.md) -- 從數個選項中選一個，顯示在一行中
- [ChoiceField](choice-field.md) -- 附有標題的選擇列
- [DropDown](drop-down.md) -- 在輸入列下方展開的清單
- [ColorSelector](color-selector.md) -- 從十六種顏色中挑選的前景色與背景色

## 清單與樹狀結構

- [ListViewer](list-viewer.md) -- 有游標的捲動清單
- [TreeView](tree-view.md) -- 可展開與摺疊分支的樹狀結構
- [HistoryList](history-list.md) -- 先前輸入過的各行，以及其背後的 `History`
- [FileList](file-list.md) -- 目錄中的檔案，供檔案對話方塊使用
- [FileDialog](file-dialog.md) -- 開啟或儲存檔案

## 日期與時間

- [DateField](date-field.md) -- 依各部分輸入的日期，附有日曆按鈕
- [DateButton](date-button.md) -- 展開日曆的按鈕，以及其中的 `Calendar`
- [TimeField](time-field.md) -- 依各部分輸入的時間，附有挑選器按鈕
- [TimeButton](time-button.md) -- 展開時間挑選器的按鈕

## 對話方塊與分組

- [Modal](modal.md) -- 有外框的方塊，在關閉之前一直佔用鍵盤
- [Dialog](dialog.md) -- 帶有一列按鈕並會傳回回答的強制回應方塊
- [GroupBox](group-box.md) -- 圍繞相關控制項、附有標題的外框
- [ScrollBar](scroll-bar.md) -- 有箭頭與捲動方塊的長條
- [TabView](tab-view.md) -- 位於標籤頁後方的頁面，以及代表其中一頁的 `TabPage`
- [TabStrip](tab-strip.md) -- 單獨的一列標籤頁

## 版面配置

- [HorizontalLayout](horizontal-layout.md) -- 子項並排
- [VerticalLayout](vertical-layout.md) -- 子項上下排列
- [GridLayout](grid-layout.md) -- 子項排成列與欄
- [DockLayout](dock-layout.md) -- 子項停靠在邊緣，其中一個填滿其餘空間
- [StackLayout](stack-layout.md) -- 子項彼此疊放，只顯示其中一個
- [Spacer](spacer.md) -- 由版面配置伸展的空白空間

## 視窗

- [Desktop](desktop.md) -- 視窗所在的圖層
- [Window](window.md) -- 可移動、調整大小與縮放的有框視窗
- [WindowList](window-list.md) -- 以清單列出開啟的視窗
- [WindowStrip](window-strip.md) -- 以一列標籤頁列出開啟的視窗
- [WindowManagerDialog](window-manager-dialog.md) -- 列出、切換與關閉視窗的對話方塊

## 選單

- [MenuBar](menu-bar.md) -- 一列選單，以及 `SubMenu`、`MenuItem` 與 `MenuLine`
- [MenuBox](menu-box.md) -- 選單拉下的方塊
- [PopupMenu](popup-menu.md) -- 可在任何地方顯示、並傳回所選項目的選單
- [ContextMenu](context-menu.md) -- 按右鍵出現的選單

## 回饋與時間

- [ProgressBar](progress-bar.md) -- 工作完成了多少
- [Spinner](spinner.md) -- 正在進行、長度未知的工作
- [Toast](toast.md) -- 會自行消失的簡短訊息
- [Timer](timer.md) -- 每隔一段時間觸發一次，在標記中宣告
- [OptionStrip](option-strip.md) -- 沿著框線邊緣排列的開關

## 打造自己的控制項

- [Control](control.md) -- 對話方塊的鍵盤所能到達的每個控制項的基底
- [Cluster](cluster.md) -- 核取方塊與選項按鈕的基底
- [Widget](widget.md) -- navkit 中螢幕上一切事物的基底
- [Tooltip](tooltip.md) -- 顯示在控制項上方的提示
