<!-- source: 89d12b181222 -->
# Phòng trưng bày widget

Mỗi widget mà navkit và navml dùng chung, mỗi widget một trang: nó trông như thế nào, cách khai báo nó trong `.nml`,
cách dựng nó trong Python, cùng các thuộc tính, sự kiện và phím của nó. Các hình ảnh được `tools/widget_shots.py` vẽ
từ chính ví dụ Python của mỗi trang, trong chủ đề mặc định của Navigator.

Hãy đọc [Hộp thoại và điều khiển](../09-dialogs-and-controls.md) và [Widget từ Python](../11-widgets-from-python.md)
trước để biết những widget này ăn khớp với nhau ra sao.

## Văn bản và nút

- [StaticText](static-text.md) -- văn bản không bao giờ nhận tiêu điểm, có ngắt dòng hoặc không
- [Label](label.md) -- một chú thích có chữ cái được đánh dấu chuyển tiêu điểm tới một điều khiển khác
- [Button](button.md) -- một nút bấm: một lệnh, hoặc một cú nhấp cần xử lý
- [ButtonRow](button-row.md) -- các nút riêng của hộp thoại, căn giữa trên một hàng

## Nhập liệu

- [InputLine](input-line.md) -- một dòng văn bản có thể sửa
- [Field](field.md) -- một chú thích, một dòng nhập và một nút lịch sử trên một hàng
- [MaskedLine](masked-line.md) -- một dòng chỉ nhận những gì mặt nạ của nó cho phép
- [MaskedField](masked-field.md) -- một dòng có mặt nạ cùng chú thích của nó
- [HexLine](hex-line.md) -- các byte gõ dưới dạng thập lục phân

## Lựa chọn

- [CheckBoxes](check-boxes.md) -- vài công tắc bật/tắt, một giá trị gồm các bit
- [RadioButtons](radio-buttons.md) -- một lựa chọn trong số vài lựa chọn
- [ChoiceLine](choice-line.md) -- một lựa chọn trong số vài lựa chọn, hiển thị trên một dòng
- [ChoiceField](choice-field.md) -- một dòng lựa chọn cùng chú thích của nó
- [DropDown](drop-down.md) -- một danh sách thả xuống bên dưới một dòng
- [ColorSelector](color-selector.md) -- màu chữ và màu nền chọn từ mười sáu màu

## Danh sách và cây

- [ListViewer](list-viewer.md) -- một danh sách cuộn có con trỏ
- [TreeView](tree-view.md) -- một cây mở và đóng các nhánh của nó
- [HistoryList](history-list.md) -- các dòng đã gõ trước đó, và `History` đứng sau chúng
- [FileList](file-list.md) -- các tệp của một thư mục, cho hộp thoại tệp
- [FileDialog](file-dialog.md) -- mở hoặc lưu một tệp

## Ngày và giờ

- [DateField](date-field.md) -- một ngày gõ theo từng phần, có nút lịch
- [DateButton](date-button.md) -- một nút thả xuống một tờ lịch, và `Calendar` bên trong nó
- [TimeField](time-field.md) -- một giờ gõ theo từng phần, có nút chọn giờ
- [TimeButton](time-button.md) -- một nút thả xuống bộ chọn giờ

## Hộp thoại và nhóm

- [Modal](modal.md) -- một hộp có khung giữ bàn phím cho đến khi đóng
- [Dialog](dialog.md) -- một modal có một hàng nút và một câu trả lời
- [GroupBox](group-box.md) -- một khung có chú thích bao quanh các điều khiển liên quan
- [ScrollBar](scroll-bar.md) -- một thanh có mũi tên và con trượt
- [TabView](tab-view.md) -- các trang nằm sau các thẻ, và `TabPage` là một trang như vậy
- [TabStrip](tab-strip.md) -- một hàng thẻ đứng riêng

## Bố cục

- [HorizontalLayout](horizontal-layout.md) -- các widget con đặt cạnh nhau
- [VerticalLayout](vertical-layout.md) -- các widget con xếp cái này dưới cái kia
- [GridLayout](grid-layout.md) -- các widget con theo hàng và cột
- [DockLayout](dock-layout.md) -- các widget con neo vào các cạnh, một widget lấp đầy phần còn lại
- [StackLayout](stack-layout.md) -- các widget con chồng lên nhau, chỉ một được hiển thị
- [Spacer](spacer.md) -- khoảng trống mà bố cục kéo giãn

## Cửa sổ

- [Desktop](desktop.md) -- lớp mà các cửa sổ nằm trên đó
- [Window](window.md) -- một cửa sổ có khung, di chuyển, đổi kích thước và phóng to được
- [WindowList](window-list.md) -- các cửa sổ đang mở dưới dạng danh sách
- [WindowStrip](window-strip.md) -- các cửa sổ đang mở dưới dạng một hàng thẻ
- [WindowManagerDialog](window-manager-dialog.md) -- hộp thoại liệt kê, chuyển và đóng cửa sổ

## Menu

- [MenuBar](menu-bar.md) -- hàng menu, với `SubMenu`, `MenuItem` và `MenuLine`
- [MenuBox](menu-box.md) -- hộp mà một menu kéo xuống
- [PopupMenu](popup-menu.md) -- một menu hiển thị ở bất cứ đâu, trả lời bằng mục đã chọn
- [ContextMenu](context-menu.md) -- menu khi nhấp chuột phải

## Phản hồi và thời gian

- [ProgressBar](progress-bar.md) -- một công việc đã xong được bao nhiêu
- [Spinner](spinner.md) -- công việc đang diễn ra, không rõ còn bao lâu
- [Toast](toast.md) -- một thông báo ngắn tự biến mất
- [Timer](timer.md) -- một nhịp sau mỗi khoảng thời gian, khai báo trong markup
- [OptionStrip](option-strip.md) -- các công tắc dọc theo cạnh khung

## Tự xây dựng

- [Control](control.md) -- lớp cơ sở của mọi điều khiển mà bàn phím của hộp thoại tới được
- [Cluster](cluster.md) -- lớp cơ sở của hộp kiểm và nút chọn
- [Widget](widget.md) -- lớp cơ sở của navkit cho mọi thứ trên màn hình
- [Tooltip](tooltip.md) -- gợi ý hiển thị trên một widget
