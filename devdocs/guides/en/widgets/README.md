# Widget showroom

Every widget navkit and navml share, one page each: what it looks like, how to declare it in `.nml`, how to build
it in Python, and its properties, events and keys. The pictures are painted from each page's own Python example, in
Navigator's default theme, by `tools/widget_shots.py`.

Read [Dialogs and controls](../09-dialogs-and-controls.md) and [Widgets from Python](../11-widgets-from-python.md)
first for how these fit together.

## Text and buttons

- [StaticText](static-text.md) -- text that is never focused, wrapped or not
- [Label](label.md) -- a caption whose marked letter focuses another control
- [Button](button.md) -- a push button: a command, or a click to handle
- [ButtonRow](button-row.md) -- a dialog's own buttons, centred in a row

## Input

- [InputLine](input-line.md) -- one line of editable text
- [Field](field.md) -- a caption, an input line and a history button in a row
- [MaskedLine](masked-line.md) -- a line that takes only what its mask allows
- [MaskedField](masked-field.md) -- a masked line with its caption
- [HexLine](hex-line.md) -- bytes typed as hexadecimal

## Choices

- [CheckBoxes](check-boxes.md) -- several on/off switches, one value of bits
- [RadioButtons](radio-buttons.md) -- one choice of several
- [ChoiceLine](choice-line.md) -- one choice of several, shown on one line
- [ChoiceField](choice-field.md) -- a choice line with its caption
- [DropDown](drop-down.md) -- a list that drops below a line
- [ColorSelector](color-selector.md) -- a foreground and background colour picked from the sixteen

## Lists and trees

- [ListViewer](list-viewer.md) -- a scrolling list with a cursor
- [TreeView](tree-view.md) -- a tree that opens and closes its branches
- [HistoryList](history-list.md) -- the lines typed before, and the `History` behind them
- [FileList](file-list.md) -- the files of a directory, for a file dialog
- [FileDialog](file-dialog.md) -- open or save a file

## Dates and times

- [DateField](date-field.md) -- a date typed in its parts, with a calendar button
- [DateButton](date-button.md) -- a button that drops a calendar, and the `Calendar` in it
- [TimeField](time-field.md) -- a time typed in its parts, with a picker button
- [TimeButton](time-button.md) -- a button that drops a time picker

## Dialogs and grouping

- [Modal](modal.md) -- a framed box that takes the keyboard until it closes
- [Dialog](dialog.md) -- a modal with a row of buttons and an answer
- [GroupBox](group-box.md) -- a frame with a caption around related controls
- [ScrollBar](scroll-bar.md) -- a bar with arrows and a thumb
- [TabView](tab-view.md) -- pages behind tabs, and the `TabPage` that is one
- [TabStrip](tab-strip.md) -- a row of tabs on its own

## Layouts

- [HorizontalLayout](horizontal-layout.md) -- children side by side
- [VerticalLayout](vertical-layout.md) -- children one under another
- [GridLayout](grid-layout.md) -- children in rows and columns
- [DockLayout](dock-layout.md) -- children docked to the edges, one filling the rest
- [StackLayout](stack-layout.md) -- children on top of each other, one shown
- [Spacer](spacer.md) -- empty room that a layout stretches

## Windows

- [Desktop](desktop.md) -- the layer windows live on
- [Window](window.md) -- a framed window that moves, resizes and zooms
- [WindowList](window-list.md) -- the open windows as a list
- [WindowStrip](window-strip.md) -- the open windows as a row of tabs
- [WindowManagerDialog](window-manager-dialog.md) -- the dialog that lists, switches and closes windows

## Menus

- [MenuBar](menu-bar.md) -- the row of menus, with `SubMenu`, `MenuItem` and `MenuLine`
- [MenuBox](menu-box.md) -- the box a menu drops
- [PopupMenu](popup-menu.md) -- a menu shown anywhere that answers the item chosen
- [ContextMenu](context-menu.md) -- the right-click menu

## Feedback and time

- [ProgressBar](progress-bar.md) -- how much of a job is done
- [Spinner](spinner.md) -- work going on, of unknown length
- [Toast](toast.md) -- a short message that goes away by itself
- [Timer](timer.md) -- a tick every so often, declared in markup
- [OptionStrip](option-strip.md) -- switches along a frame's edge

## Building your own

- [Control](control.md) -- the base of every control a dialog's keyboard reaches
- [Cluster](cluster.md) -- the base of check boxes and radio buttons
- [Widget](widget.md) -- navkit's base of everything on the screen
- [Tooltip](tooltip.md) -- the hint shown over a widget
