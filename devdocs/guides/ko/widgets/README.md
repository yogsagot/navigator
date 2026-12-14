<!-- source: 89d12b181222 -->
# 위젯 쇼룸

navkit과 navml이 공유하는 모든 위젯을 하나에 한 페이지씩 다룹니다. 어떻게 보이는지, `.nml`에서 어떻게 선언하는지,
Python에서 어떻게 만드는지, 그리고 그 프로퍼티, 이벤트, 키입니다. 그림은 각 페이지의 Python 예제로부터
`tools/widget_shots.py`가 Navigator의 기본 테마로 그린 것입니다.

이것들이 어떻게 맞물리는지는 먼저 [대화 상자와 컨트롤](../09-dialogs-and-controls.md)과
[Python에서 위젯 다루기](../11-widgets-from-python.md)를 읽으십시오.

## 텍스트와 단추

- [StaticText](static-text.md) -- 포커스를 받지 않는 텍스트, 줄바꿈하거나 하지 않음
- [Label](label.md) -- 표시된 글자로 다른 컨트롤에 포커스를 주는 캡션
- [Button](button.md) -- 누름 단추: 명령, 또는 처리할 클릭
- [ButtonRow](button-row.md) -- 대화 상자 자신의 단추들을 한 행의 가운데에 놓음

## 입력

- [InputLine](input-line.md) -- 편집할 수 있는 텍스트 한 줄
- [Field](field.md) -- 캡션, 입력줄, 기록 단추를 한 행에
- [MaskedLine](masked-line.md) -- 마스크가 허용하는 것만 받는 줄
- [MaskedField](masked-field.md) -- 캡션이 붙은 마스크 줄
- [HexLine](hex-line.md) -- 16진수로 입력하는 바이트

## 선택

- [CheckBoxes](check-boxes.md) -- 여러 개의 켜기/끄기 스위치, 비트로 된 값 하나
- [RadioButtons](radio-buttons.md) -- 여럿 중 하나를 선택
- [ChoiceLine](choice-line.md) -- 여럿 중 하나를 선택, 한 줄에 표시
- [ChoiceField](choice-field.md) -- 캡션이 붙은 선택 줄
- [DropDown](drop-down.md) -- 줄 아래로 펼쳐지는 목록
- [ColorSelector](color-selector.md) -- 열여섯 색 가운데서 고르는 전경색과 배경색

## 목록과 트리

- [ListViewer](list-viewer.md) -- 커서가 있는 스크롤 목록
- [TreeView](tree-view.md) -- 가지를 열고 닫는 트리
- [HistoryList](history-list.md) -- 앞서 입력한 줄들과 그 뒤의 `History`
- [FileList](file-list.md) -- 파일 대화 상자를 위한, 디렉터리의 파일들
- [FileDialog](file-dialog.md) -- 파일 열기 또는 저장

## 날짜와 시각

- [DateField](date-field.md) -- 부분별로 입력하는 날짜, 달력 단추 포함
- [DateButton](date-button.md) -- 달력을 펼치는 단추와 그 안의 `Calendar`
- [TimeField](time-field.md) -- 부분별로 입력하는 시각, 선택기 단추 포함
- [TimeButton](time-button.md) -- 시각 선택기를 펼치는 단추

## 대화 상자와 묶음

- [Modal](modal.md) -- 닫힐 때까지 키보드를 가져가는 테두리 있는 상자
- [Dialog](dialog.md) -- 단추 행과 응답이 있는 모달
- [GroupBox](group-box.md) -- 관련된 컨트롤을 둘러싸는 캡션 있는 테두리
- [ScrollBar](scroll-bar.md) -- 화살표와 썸이 있는 막대
- [TabView](tab-view.md) -- 탭 뒤의 페이지들과, 그 하나인 `TabPage`
- [TabStrip](tab-strip.md) -- 그것만으로 된 탭의 행

## 레이아웃

- [HorizontalLayout](horizontal-layout.md) -- 나란히 놓인 자식들
- [VerticalLayout](vertical-layout.md) -- 위아래로 놓인 자식들
- [GridLayout](grid-layout.md) -- 행과 열로 놓인 자식들
- [DockLayout](dock-layout.md) -- 가장자리에 붙은 자식들, 하나가 나머지를 채움
- [StackLayout](stack-layout.md) -- 겹쳐 놓인 자식들, 하나만 보임
- [Spacer](spacer.md) -- 레이아웃이 늘이는 빈 공간

## 창

- [Desktop](desktop.md) -- 창들이 놓이는 층
- [Window](window.md) -- 옮기고, 크기를 바꾸고, 확대할 수 있는 테두리 있는 창
- [WindowList](window-list.md) -- 열린 창들을 목록으로
- [WindowStrip](window-strip.md) -- 열린 창들을 탭의 행으로
- [WindowManagerDialog](window-manager-dialog.md) -- 창을 나열하고, 전환하고, 닫는 대화 상자

## 메뉴

- [MenuBar](menu-bar.md) -- `SubMenu`, `MenuItem`, `MenuLine`을 가진 메뉴의 행
- [MenuBox](menu-box.md) -- 메뉴가 펼치는 상자
- [PopupMenu](popup-menu.md) -- 어디에나 표시되어 선택한 항목을 응답하는 메뉴
- [ContextMenu](context-menu.md) -- 오른쪽 클릭 메뉴

## 피드백과 시간

- [ProgressBar](progress-bar.md) -- 작업이 얼마나 끝났는지
- [Spinner](spinner.md) -- 길이를 알 수 없는 진행 중인 작업
- [Toast](toast.md) -- 저절로 사라지는 짧은 메시지
- [Timer](timer.md) -- 마크업에 선언하는, 일정 간격의 틱
- [OptionStrip](option-strip.md) -- 테두리 가장자리를 따라 놓인 스위치들

## 직접 만들기

- [Control](control.md) -- 대화 상자의 키보드가 닿는 모든 컨트롤의 기반
- [Cluster](cluster.md) -- 확인란과 라디오 단추의 기반
- [Widget](widget.md) -- 화면 위 모든 것의 navkit 기반
- [Tooltip](tooltip.md) -- 위젯 위에 표시되는 힌트
