<!-- source: 224a1c60d88c -->
# 程式設計指南

每篇指南文字精簡、程式碼為主。第一次閱讀時請依序讀：每一篇都建立在前面幾篇之上。文中的名稱連結到[程式庫參考](../../reference/README.md)。

## navkit：應用程式核心

1. [概觀](01-overview.md) -- 三個層次、儲存庫、第一個應用程式
2. [事件迴圈](02-event-loop.md) -- 一個 asyncio 迴圈、批次、副作用、畫格、任務與執行緒
3. [控制項](03-widgets.md) -- 幾何、繪製、焦點、輸入、控制項樹及其生命週期
4. [反應式值](04-reactive.md) -- `reactive`、`computed`、`effect` 與繫結
5. [事件、命令與按鍵](05-events-commands-keys.md) -- 發出事件、命令、按鍵表、按鍵列
6. [樣式表](06-stylesheets.md) -- `.nss`、層疊、部件與樣式屬性

## navml：標記語言與控制項程式庫

7. [`.nml` 語言](07-nml-syntax.md) -- 從頭到尾看一份文件
8. [元件](08-components.md) -- 標記與 Python 兩半、`navml build`、混入類別
9. [對話方塊與控制項](09-dialogs-and-controls.md) -- 建立對話方塊、執行它、讀取它的回答
10. [視窗與選單](10-windows-and-menus.md) -- 桌面、視窗、選單列、快顯選單
11. [從 Python 使用控制項](11-widgets-from-python.md) -- 在程式碼中建立、變更、繫結、移除與關閉
12. [資料庫](12-database.md) -- 模型、查詢與模型文件
13. [翻譯與從右到左的文字](13-i18n.md) -- `tr`、翻譯目錄、以 bidi 安全的方式繪製文字

[控制項展示](widgets/README.md)為每個共用控制項提供一頁：一張圖片、標記、以 Python 寫成的相同內容，以及它的屬性與按鍵。

## Navigator：檔案管理員

14. [Navigator 的內部](14-navigator-app.md) -- 應用程式、面板、命令、設定、檔案操作、磁碟機
15. [撰寫外掛程式](15-plugins.md) -- 從 `plugin.toml` 到已註冊的命令，一個外掛程式的全貌
16. [測試](16-testing.md) -- 以無畫面方式執行應用程式並對其斷言
17. [擴充編輯器與檢視器](17-editor-extensions.md) -- 編輯器擴充功能及其標示、作用於編輯器的命令、文字旁的窗格、像 F3 那樣轉譯
