/* Utilities > Services, not DN's: dressed as Process list is.  A failed
   unit bold and underlined (a colour of its own was unreadable on some
   themes' list ground), an inactive one dim, a masked one
   italic. */
ServiceWindow,
ServiceWindow:active                             { fg: $dialog-frame-background-fg; bg: $dialog-frame-background-bg; bold: $dialog-frame-background-bold; dim: $dialog-frame-background-dim; italic: $dialog-frame-background-italic; underline: $dialog-frame-background-underline; reverse: $dialog-frame-background-reverse }
ServiceWindow::title,
ServiceWindow:active::title                      { fg: $dialog-frame-background-fg; bg: $dialog-frame-background-bg; bold: $dialog-frame-background-bold; dim: $dialog-frame-background-dim; italic: $dialog-frame-background-italic; underline: $dialog-frame-background-underline; reverse: $dialog-frame-background-reverse }
ServiceWindow::icon                              { fg: $dialog-frame-icons-fg; bg: $dialog-frame-icons-bg; bold: $dialog-frame-icons-bold; dim: $dialog-frame-icons-dim; italic: $dialog-frame-icons-italic; underline: $dialog-frame-icons-underline; reverse: $dialog-frame-icons-reverse }
ServiceWindow ServiceList                          { fg: $dialog-list-normal-fg; bg: $dialog-list-normal-bg; bold: $dialog-list-normal-bold; dim: $dialog-list-normal-dim; italic: $dialog-list-normal-italic; underline: $dialog-list-normal-underline; reverse: $dialog-list-normal-reverse }
ServiceWindow ServiceList::row:selected            { fg: $dialog-list-focused-fg; bg: $dialog-list-focused-bg; bold: $dialog-list-focused-bold; dim: $dialog-list-focused-dim; italic: $dialog-list-focused-italic; underline: $dialog-list-focused-underline; reverse: $dialog-list-focused-reverse }
ServiceWindow ServiceList::divider                 { fg: $dialog-list-divider-fg; bg: $dialog-list-divider-bg; bold: $dialog-list-divider-bold; dim: $dialog-list-divider-dim; italic: $dialog-list-divider-italic; underline: $dialog-list-divider-underline; reverse: $dialog-list-divider-reverse }
ServiceWindow ServiceList::heading                 { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg; bold: $dialog-label-normal-bold; dim: $dialog-label-normal-dim; italic: $dialog-label-normal-italic; underline: $dialog-label-normal-underline; reverse: $dialog-label-normal-reverse }
ServiceWindow ScrollBar                          { fg: $dialog-scroll-bar-page-fg; bg: $dialog-scroll-bar-page-bg; bold: $dialog-scroll-bar-page-bold; dim: $dialog-scroll-bar-page-dim; italic: $dialog-scroll-bar-page-italic; underline: $dialog-scroll-bar-page-underline; reverse: $dialog-scroll-bar-page-reverse }
ServiceWindow ScrollBar::arrow,
ServiceWindow ScrollBar::thumb                   { fg: $dialog-scroll-bar-icons-fg; bg: $dialog-scroll-bar-icons-bg; bold: $dialog-scroll-bar-icons-bold; dim: $dialog-scroll-bar-icons-dim; italic: $dialog-scroll-bar-icons-italic; underline: $dialog-scroll-bar-icons-underline; reverse: $dialog-scroll-bar-icons-reverse }
ServiceWindow ServiceList::row.inactive        { dim: true }
ServiceWindow ServiceList::row.masked          { italic: true }
ServiceWindow ServiceList::row.failed          { bold: true; underline: true }
