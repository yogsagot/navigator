<!-- source: 89d12b181222 -->
# โชว์รูมวิดเจ็ต

วิดเจ็ตทุกตัวที่ navkit และ navml ใช้ร่วมกัน ตัวละหนึ่งหน้า: หน้าตาเป็นอย่างไร ประกาศใน `.nml` อย่างไร สร้างใน Python อย่างไร และมีพร็อพเพอร์ตี เหตุการณ์ และปุ่มอะไรบ้าง ภาพวาดจากตัวอย่าง Python ของแต่ละหน้าเอง ในธีมเริ่มต้นของ Navigator โดย `tools/widget_shots.py`

อ่าน [กล่องโต้ตอบและตัวควบคุม](../09-dialogs-and-controls.md) และ [วิดเจ็ตจาก Python](../11-widgets-from-python.md) ก่อน เพื่อดูว่าสิ่งเหล่านี้ประกอบเข้าด้วยกันอย่างไร

## ข้อความและปุ่ม

- [StaticText](static-text.md) -- ข้อความที่ไม่เคยได้รับโฟกัส จะตัดบรรทัดหรือไม่ก็ได้
- [Label](label.md) -- ป้าย (caption) ที่ตัวอักษรที่ทำเครื่องหมายไว้ย้ายโฟกัสไปยังตัวควบคุมอื่น
- [Button](button.md) -- ปุ่มกด: คำสั่ง หรือการคลิกที่ต้องจัดการ
- [ButtonRow](button-row.md) -- ปุ่มของกล่องโต้ตอบเอง จัดกึ่งกลางเป็นแถว

## การป้อนข้อมูล

- [InputLine](input-line.md) -- ข้อความที่แก้ไขได้หนึ่งบรรทัด
- [Field](field.md) -- ป้าย ช่องป้อนข้อมูล และปุ่มประวัติเรียงเป็นแถว
- [MaskedLine](masked-line.md) -- บรรทัดที่รับเฉพาะสิ่งที่มาสก์อนุญาต
- [MaskedField](masked-field.md) -- บรรทัดแบบมาสก์พร้อมป้ายของมัน
- [HexLine](hex-line.md) -- ไบต์ที่พิมพ์เป็นเลขฐานสิบหก

## ตัวเลือก

- [CheckBoxes](check-boxes.md) -- สวิตช์เปิด/ปิดหลายตัว ค่าเดียวที่เป็นบิต
- [RadioButtons](radio-buttons.md) -- เลือกหนึ่งจากหลายตัวเลือก
- [ChoiceLine](choice-line.md) -- เลือกหนึ่งจากหลายตัวเลือก แสดงในบรรทัดเดียว
- [ChoiceField](choice-field.md) -- บรรทัดตัวเลือกพร้อมป้ายของมัน
- [DropDown](drop-down.md) -- รายการที่เปิดลงมาใต้บรรทัด
- [ColorSelector](color-selector.md) -- สีตัวอักษรและสีพื้นหลังที่เลือกจากสิบหกสี

## รายการและต้นไม้

- [ListViewer](list-viewer.md) -- รายการที่เลื่อนได้และมีเคอร์เซอร์
- [TreeView](tree-view.md) -- ต้นไม้ที่เปิดและปิดกิ่งของมันได้
- [HistoryList](history-list.md) -- บรรทัดที่เคยพิมพ์ไว้ก่อน และ `History` ที่อยู่เบื้องหลัง
- [FileList](file-list.md) -- ไฟล์ของไดเรกทอรี สำหรับกล่องโต้ตอบไฟล์
- [FileDialog](file-dialog.md) -- เปิดหรือบันทึกไฟล์

## วันที่และเวลา

- [DateField](date-field.md) -- วันที่ที่พิมพ์ทีละส่วน พร้อมปุ่มปฏิทิน
- [DateButton](date-button.md) -- ปุ่มที่เปิดปฏิทินลงมา และ `Calendar` ที่อยู่ข้างใน
- [TimeField](time-field.md) -- เวลาที่พิมพ์ทีละส่วน พร้อมปุ่มตัวเลือกค่า (picker)
- [TimeButton](time-button.md) -- ปุ่มที่เปิดตัวเลือกค่าเวลา (picker) ลงมา

## กล่องโต้ตอบและการจัดกลุ่ม

- [Modal](modal.md) -- กล่องมีกรอบที่ยึดแป้นพิมพ์ไว้จนกว่าจะปิด
- [Dialog](dialog.md) -- โมดัล (modal) ที่มีแถวปุ่มและคำตอบ
- [GroupBox](group-box.md) -- กรอบที่มีป้ายล้อมรอบตัวควบคุมที่เกี่ยวข้องกัน
- [ScrollBar](scroll-bar.md) -- แถบที่มีลูกศรและตัวเลื่อน (thumb)
- [TabView](tab-view.md) -- หน้าที่อยู่หลังแท็บ และ `TabPage` ที่เป็นหนึ่งหน้า
- [TabStrip](tab-strip.md) -- แถวของแท็บที่อยู่ลำพัง

## เลย์เอาต์

- [HorizontalLayout](horizontal-layout.md) -- ลูกเรียงเคียงกัน
- [VerticalLayout](vertical-layout.md) -- ลูกเรียงต่อกันลงมา
- [GridLayout](grid-layout.md) -- ลูกเรียงเป็นแถวและคอลัมน์
- [DockLayout](dock-layout.md) -- ลูกที่ยึดชิดขอบ โดยตัวหนึ่งเติมส่วนที่เหลือ
- [StackLayout](stack-layout.md) -- ลูกซ้อนทับกัน แสดงทีละตัว
- [Spacer](spacer.md) -- ที่ว่างที่เลย์เอาต์ยืดออก

## หน้าต่าง

- [Desktop](desktop.md) -- ชั้นที่หน้าต่างอาศัยอยู่
- [Window](window.md) -- หน้าต่างมีกรอบที่ย้าย ปรับขนาด และขยายได้
- [WindowList](window-list.md) -- หน้าต่างที่เปิดอยู่ในรูปรายการ
- [WindowStrip](window-strip.md) -- หน้าต่างที่เปิดอยู่ในรูปแถวของแท็บ
- [WindowManagerDialog](window-manager-dialog.md) -- กล่องโต้ตอบที่แสดงรายการ สลับ และปิดหน้าต่าง

## เมนู

- [MenuBar](menu-bar.md) -- แถวของเมนู พร้อม `SubMenu`, `MenuItem` และ `MenuLine`
- [MenuBox](menu-box.md) -- กล่องที่เมนูเปิดลงมา
- [PopupMenu](popup-menu.md) -- เมนูที่แสดงได้ทุกที่และตอบรายการที่เลือก
- [ContextMenu](context-menu.md) -- เมนูคลิกขวา

## การแจ้งผลและเวลา

- [ProgressBar](progress-bar.md) -- งานเสร็จไปมากเพียงใด
- [Spinner](spinner.md) -- งานที่กำลังดำเนินอยู่ โดยไม่รู้ว่าจะนานเท่าใด
- [Toast](toast.md) -- ข้อความสั้นที่หายไปเอง
- [Timer](timer.md) -- จังหวะ (tick) เป็นระยะ ประกาศในมาร์กอัป
- [OptionStrip](option-strip.md) -- สวิตช์ตามขอบของกรอบ

## สร้างของคุณเอง

- [Control](control.md) -- คลาสฐานของตัวควบคุมทุกตัวที่แป้นพิมพ์ของกล่องโต้ตอบเข้าถึงได้
- [Cluster](cluster.md) -- คลาสฐานของช่องทำเครื่องหมายและปุ่มตัวเลือก
- [Widget](widget.md) -- คลาสฐานของ navkit สำหรับทุกสิ่งบนหน้าจอ
- [Tooltip](tooltip.md) -- คำใบ้ที่แสดงเหนือวิดเจ็ต
