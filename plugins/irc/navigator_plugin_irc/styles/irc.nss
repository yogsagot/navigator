/* The IRC window, dressed as the editor is: its frame, its text, its tabs.  Nicks take the
   syntax colours first, then four of the terminal's own. */
IrcWindow                              { fg: $editor-frame-passive-fg; bg: $editor-frame-passive-bg; bold: $editor-frame-passive-bold; dim: $editor-frame-passive-dim; italic: $editor-frame-passive-italic; underline: $editor-frame-passive-underline; reverse: $editor-frame-passive-reverse }
IrcWindow:active                       { fg: $editor-frame-active-fg; bg: $editor-frame-active-bg; bold: $editor-frame-active-bold; dim: $editor-frame-active-dim; italic: $editor-frame-active-italic; underline: $editor-frame-active-underline; reverse: $editor-frame-active-reverse }
IrcWindow:active::title                { fg: $editor-frame-title-fg; bg: $editor-frame-title-bg; bold: $editor-frame-title-bold; dim: $editor-frame-title-dim; italic: $editor-frame-title-italic; underline: $editor-frame-title-underline; reverse: $editor-frame-title-reverse }
IrcWindow::icon                        { fg: $editor-frame-icons-fg; bg: $editor-frame-icons-bg; bold: $editor-frame-icons-bold; dim: $editor-frame-icons-dim; italic: $editor-frame-icons-italic; underline: $editor-frame-icons-underline; reverse: $editor-frame-icons-reverse }
IrcWindow StaticText                   { fg: $editor-frame-active-fg; bg: $editor-frame-active-bg; bold: $editor-frame-active-bold }

IrcWindow MessageLog,
IrcWindow NickList,
IrcWindow InputLine                    { fg: $editor-normal-text-fg; bg: $editor-normal-text-bg; bold: $editor-normal-text-bold; dim: $editor-normal-text-dim; italic: $editor-normal-text-italic; underline: $editor-normal-text-underline; reverse: $editor-normal-text-reverse }
IrcWindow NickList::row:selected       { fg: $editor-selected-text-fg; bg: $editor-selected-text-bg }
IrcWindow NickList::mark               { fg: $editor-highlight-symbols-fg; bg: $editor-normal-text-bg; bold: true }
IrcWindow NickList::mark:selected      { fg: $editor-selected-text-fg; bg: $editor-selected-text-bg }
IrcWindow NickList::away               { fg: $editor-highlight-comments-fg; bg: $editor-normal-text-bg; dim: true }

IrcWindow MessageLog::time             { fg: $editor-highlight-comments-fg; bg: $editor-normal-text-bg }
IrcWindow MessageLog::text             { fg: $editor-normal-text-fg; bg: $editor-normal-text-bg }
IrcWindow MessageLog::own              { fg: $editor-normal-text-fg; bg: $editor-normal-text-bg; bold: true }
IrcWindow MessageLog::action           { fg: $editor-highlight-strings-fg; bg: $editor-normal-text-bg; italic: true }
IrcWindow MessageLog::notice           { fg: $editor-highlight-numbers-fg; bg: $editor-normal-text-bg }
IrcWindow MessageLog::event            { fg: $editor-highlight-comments-fg; bg: $editor-normal-text-bg }
IrcWindow MessageLog::error            { fg: light_red; bg: $editor-normal-text-bg; bold: true }
IrcWindow MessageLog::highlight        { fg: yellow; bg: $editor-normal-text-bg; bold: true }
IrcWindow MessageLog::link             { fg: light_cyan; bg: $editor-normal-text-bg; underline: true }
IrcWindow MessageLog::more             { fg: $editor-selected-text-fg; bg: $editor-selected-text-bg }
IrcWindow MessageLog::nick0            { fg: $editor-highlight-strings-fg; bg: $editor-normal-text-bg }
IrcWindow MessageLog::nick1            { fg: $editor-highlight-numbers-fg; bg: $editor-normal-text-bg }
IrcWindow MessageLog::nick2            { fg: $editor-highlight-symbols-fg; bg: $editor-normal-text-bg }
IrcWindow MessageLog::nick3            { fg: light_green; bg: $editor-normal-text-bg }
IrcWindow MessageLog::nick4            { fg: light_magenta; bg: $editor-normal-text-bg }
IrcWindow MessageLog::nick5            { fg: light_cyan; bg: $editor-normal-text-bg }
IrcWindow MessageLog::nick6            { fg: light_blue; bg: $editor-normal-text-bg }
IrcWindow MessageLog::nick7            { fg: light_red; bg: $editor-normal-text-bg }
