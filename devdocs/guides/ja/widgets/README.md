<!-- source: 89d12b181222 -->
# ウィジェットショールーム

navkit と navml が共有するすべてのウィジェットを 1 ページずつ紹介します。見た目、`.nml` での宣言のしかた、Python での組み立て方、そしてプロパティ、イベント、キーです。図は、各ページ自身の Python の例から、Navigator の既定のテーマで `tools/widget_shots.py` が描画したものです。

これらがどう組み合わさるかは、先に [ダイアログとコントロール](../09-dialogs-and-controls.md) と [Python から扱うウィジェット](../11-widgets-from-python.md) を読んでください。

## テキストとボタン

- [StaticText](static-text.md) -- フォーカスを受けないテキスト。折り返すこともしないこともある
- [Label](label.md) -- 示した文字で別のコントロールにフォーカスを移すキャプション
- [Button](button.md) -- 押しボタン: コマンド、または処理するクリック
- [ButtonRow](button-row.md) -- ダイアログ自身のボタン。1 行の中央に並ぶ

## 入力

- [InputLine](input-line.md) -- 編集できる 1 行のテキスト
- [Field](field.md) -- キャプション、入力行、履歴ボタンを 1 行に並べたもの
- [MaskedLine](masked-line.md) -- マスクが許すものだけを受け付ける行
- [MaskedField](masked-field.md) -- キャプション付きのマスク付き行
- [HexLine](hex-line.md) -- 16 進数で入力するバイト列

## 選択

- [CheckBoxes](check-boxes.md) -- いくつかのオン/オフのスイッチ。値はビットを並べた 1 つの値
- [RadioButtons](radio-buttons.md) -- いくつかの中から 1 つを選ぶ
- [ChoiceLine](choice-line.md) -- いくつかの中から 1 つを選び、1 行に表示する
- [ChoiceField](choice-field.md) -- キャプション付きの選択行
- [DropDown](drop-down.md) -- 行の下にドロップするリスト
- [ColorSelector](color-selector.md) -- 16 色から選ぶ前景色と背景色

## リストとツリー

- [ListViewer](list-viewer.md) -- カーソルを持つスクロールするリスト
- [TreeView](tree-view.md) -- 枝を開いたり閉じたりするツリー
- [HistoryList](history-list.md) -- 以前に入力した行と、その背後にある `History`
- [FileList](file-list.md) -- ファイルダイアログのための、ディレクトリ内のファイル
- [FileDialog](file-dialog.md) -- ファイルを開く、または保存する

## 日付と時刻

- [DateField](date-field.md) -- 部分ごとに入力する日付。カレンダーボタン付き
- [DateButton](date-button.md) -- カレンダーをドロップするボタンと、その中の `Calendar`
- [TimeField](time-field.md) -- 部分ごとに入力する時刻。選択ボタン付き
- [TimeButton](time-button.md) -- 時刻の選択をドロップするボタン

## ダイアログとグループ化

- [Modal](modal.md) -- 閉じるまでキーボードを受け取る枠付きのボックス
- [Dialog](dialog.md) -- ボタンの行と答えを持つモーダル
- [GroupBox](group-box.md) -- 関連するコントロールを囲む、キャプション付きの枠
- [ScrollBar](scroll-bar.md) -- 矢印とつまみを持つバー
- [TabView](tab-view.md) -- タブの後ろにあるページと、その 1 つである `TabPage`
- [TabStrip](tab-strip.md) -- 単独のタブの行

## レイアウト

- [HorizontalLayout](horizontal-layout.md) -- 子を横に並べる
- [VerticalLayout](vertical-layout.md) -- 子を縦に並べる
- [GridLayout](grid-layout.md) -- 子を行と列に並べる
- [DockLayout](dock-layout.md) -- 子を端に寄せ、1 つが残りを埋める
- [StackLayout](stack-layout.md) -- 子を重ね、1 つだけを表示する
- [Spacer](spacer.md) -- レイアウトが伸ばす空きスペース

## ウィンドウ

- [Desktop](desktop.md) -- ウィンドウが置かれる層
- [Window](window.md) -- 移動、サイズ変更、最大化ができる枠付きのウィンドウ
- [WindowList](window-list.md) -- 開いているウィンドウをリストで表示する
- [WindowStrip](window-strip.md) -- 開いているウィンドウをタブの行で表示する
- [WindowManagerDialog](window-manager-dialog.md) -- ウィンドウを一覧表示し、切り替え、閉じるダイアログ

## メニュー

- [MenuBar](menu-bar.md) -- メニューの行。`SubMenu`、`MenuItem`、`MenuLine` とともに
- [MenuBox](menu-box.md) -- メニューがドロップするボックス
- [PopupMenu](popup-menu.md) -- どこにでも表示でき、選ばれた項目を答えるメニュー
- [ContextMenu](context-menu.md) -- 右クリックのメニュー

## フィードバックと時間

- [ProgressBar](progress-bar.md) -- 作業がどれだけ終わったか
- [Spinner](spinner.md) -- 長さのわからない作業が進行中であること
- [Toast](toast.md) -- ひとりでに消える短いメッセージ
- [Timer](timer.md) -- マークアップで宣言する、一定間隔のティック
- [OptionStrip](option-strip.md) -- 枠の縁に沿って並ぶスイッチ

## 自分で作る

- [Control](control.md) -- ダイアログのキーボードが届くすべてのコントロールの基底
- [Cluster](cluster.md) -- チェックボックスとラジオボタンの基底
- [Widget](widget.md) -- 画面上のすべてのものの、navkit における基底
- [Tooltip](tooltip.md) -- ウィジェットの上に表示されるヒント
