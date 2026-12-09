/*
 * What Navigator's screens are made of -- and deliberately not what colour
 * they are.
 *
 * Every value here is a variable, and this file defines none of them: the
 * numbers live in `themes/*.nss', each of which is a DOS Navigator `.PAL'
 * palette decoded by `tools/palconv.py'.  So this sheet does not parse on its
 * own, and is always loaded with a palette after it:
 *
 *     read(SCHEME_PATH, THEMES / "norton.nss")
 *
 * which is what `python -m navigator --theme norton' does.  The alternative --
 * carrying the default palette here as well -- would have meant one scheme
 * spelled out twice, hand-copied here and generated in `themes/default.nss',
 * and the two drifting the first time a slot was corrected.
 *
 * Most of what this file says is what it does not say: a part with no rule of
 * its own inherits the widget that paints it, so the panel footer, the error
 * line and an ordinary listing row need no declarations at all.
 *
 * `bold' appears exactly once, on directory rows, and is a deliberate
 * departure rather than a transcription slip.  DOS Navigator had no bold at
 * all: an attribute byte carries four bits of foreground, so intensity is a
 * colour there and `white' is already the bright form of `light_gray'.  It is
 * set here because a listing reads better with directories emphasised.  The
 * cost is that a terminal rendering bold as bright will brighten a colour that
 * is already the bright one, so if directories ever stop standing out against
 * an ordinary row, this is the line to look at.
 *
 * Nowhere else, and nowhere in a theme: a palette defines colours only, so a
 * `.PAL' cannot introduce a property no DOS attribute could carry.
 */

Shell { fg: $desktop-fg; bg: $desktop-bg; bold: $desktop-bold; dim: $desktop-dim; italic: $desktop-italic; underline: $desktop-underline; reverse: $desktop-reverse }

/* A window on the desktop takes the File Manager's frame slots [80-82]: the
   one window that exists is the file manager, and the frame colours are what
   DOS Navigator's CDoubleWindow palette gives it.  The active window is drawn
   double, as a focused panel is. */
Window              { fg: $frame-fg; bg: $frame-bg; border: single; bold: $frame-bold; dim: $frame-dim; italic: $frame-italic; underline: $frame-underline; reverse: $frame-reverse }
Window:active       { fg: $active-frame-fg; bg: $active-frame-bg; border: double; bold: $active-frame-bold; dim: $active-frame-dim; italic: $active-frame-italic; underline: $active-frame-underline; reverse: $active-frame-reverse }
Window::title       { fg: $frame-fg; bg: $frame-bg; bold: $frame-bold; dim: $frame-dim; italic: $frame-italic; underline: $frame-underline; reverse: $frame-reverse }
Window:active::title { fg: $active-frame-fg; bg: $active-frame-bg; bold: $active-frame-bold; dim: $active-frame-dim; italic: $active-frame-italic; underline: $active-frame-underline; reverse: $active-frame-reverse }
Window::icon        { fg: $frame-icon-fg; bg: $frame-icon-bg; bold: $frame-icon-bold; dim: $frame-icon-dim; italic: $frame-icon-italic; underline: $frame-icon-underline; reverse: $frame-icon-reverse }

/* The calculator and the game are dialogs DN put on the desktop as windows,
   and TVDEMO's calendar beside them (Utilities > Calendar, not DN's): a
   dialog's colours, the frame single while another window is in front. */
CalculatorWindow,
CalendarWindow,
GameWindow                     { fg: $dialog-frame-background-fg; bg: $dialog-frame-background-bg; bold: $dialog-frame-background-bold; dim: $dialog-frame-background-dim; italic: $dialog-frame-background-italic; underline: $dialog-frame-background-underline; reverse: $dialog-frame-background-reverse }
CalculatorWindow:active,
CalendarWindow:active,
GameWindow:active              { fg: $dialog-frame-background-fg; bg: $dialog-frame-background-bg; bold: $dialog-frame-background-bold; dim: $dialog-frame-background-dim; italic: $dialog-frame-background-italic; underline: $dialog-frame-background-underline; reverse: $dialog-frame-background-reverse }
CalculatorWindow::title,
CalculatorWindow:active::title,
CalendarWindow::title,
CalendarWindow:active::title,
GameWindow::title,
GameWindow:active::title       { fg: $dialog-frame-background-fg; bg: $dialog-frame-background-bg; bold: $dialog-frame-background-bold; dim: $dialog-frame-background-dim; italic: $dialog-frame-background-italic; underline: $dialog-frame-background-underline; reverse: $dialog-frame-background-reverse }
CalculatorWindow::icon,
CalendarWindow::icon,
GameWindow::icon               { fg: $dialog-frame-icons-fg; bg: $dialog-frame-icons-bg; bold: $dialog-frame-icons-bold; dim: $dialog-frame-icons-dim; italic: $dialog-frame-icons-italic; underline: $dialog-frame-icons-underline; reverse: $dialog-frame-icons-reverse }

/* A panel's own colours are its listing colours, which is also what the frame
   and the fill inherit -- as in the original, where the frame and the interior
   of a file panel share a background and differ only in intensity. */
Panel               { fg: $panel-fg; bg: $panel-bg; border: single; icons: auto; bold: $panel-bold; dim: $panel-dim; italic: $panel-italic; underline: $panel-underline; reverse: $panel-reverse }
/* A departure: the option strip on each panel's bottom frame (OptionStrip),
   as the editor's -- in the frame's colours, an option that is on reversed,
   one that cannot run now faint. */
Panel OptionStrip   { fg: $panel-fg; bg: $panel-bg; bold: $panel-bold; dim: $panel-dim; italic: $panel-italic; underline: $panel-underline; reverse: $panel-reverse }
Panel OptionStrip::item:checked  { reverse: true }
Panel OptionStrip::item:disabled { dim: true }
Panel:focused       { border: double }

/* The path across the top frame. `TTopView.Draw' picks between these two on
   `sfSelected', which is this `:active'. */
Panel::title        { fg: $title-fg; bg: $title-bg; bold: $title-bold; dim: $title-dim; italic: $title-italic; underline: $title-underline; reverse: $title-reverse }
Panel:focused::title { fg: $active-title-fg; bg: $active-title-bg; bold: $active-title-bold; dim: $active-title-dim; italic: $active-title-italic; underline: $active-title-underline; reverse: $active-title-reverse }

/* These two tie on specificity -- a class and a state each -- so source order
   is what settles a directory under the cursor, and the cursor has to come
   second. Both name `fg' and `bg', so the winner takes the row outright; were
   either to mention a property the other left out, the per-property cascade
   would carry that one property across from the loser. */
Panel::row.directory { fg: $directory-fg; bg: $directory-bg; bold: $directory-bold; dim: $directory-dim; italic: $directory-italic; underline: $directory-underline; reverse: $directory-reverse }

/* What kind of file a row is (`navigator/lib/appearance/filetypes.py'): DOS Navigator's
   categories by mask and Midnight Commander's classes by type, a row taking
   at most one and the type winning.  All tie with `.directory' and the two
   rules after them, so they sit between: a link to a directory is coloured a
   link (keeping `.directory''s bold), and the cursor and a tag still win.
   Executables [173] and Archives [174] are DN's own slots; the rest are
   Navigator's variables, each an alias of one of DN's Custom 1-5
   [175-181] -- see `DERIVED' in `tools/palconv.py'. */
Panel::row.executable { fg: $executable-fg; bg: $executable-bg; bold: $executable-bold; dim: $executable-dim; italic: $executable-italic; underline: $executable-underline; reverse: $executable-reverse }
Panel::row.archive    { fg: $archive-fg;    bg: $archive-bg; bold: $archive-bold; dim: $archive-dim; italic: $archive-italic; underline: $archive-underline; reverse: $archive-reverse }
Panel::row.image      { fg: $image-fg;      bg: $image-bg; bold: $image-bold; dim: $image-dim; italic: $image-italic; underline: $image-underline; reverse: $image-reverse }
Panel::row.media      { fg: $media-fg;      bg: $media-bg; bold: $media-bold; dim: $media-dim; italic: $media-italic; underline: $media-underline; reverse: $media-reverse }
Panel::row.document   { fg: $document-fg;   bg: $document-bg; bold: $document-bold; dim: $document-dim; italic: $document-italic; underline: $document-underline; reverse: $document-reverse }
Panel::row.source     { fg: $source-fg;     bg: $source-bg; bold: $source-bold; dim: $source-dim; italic: $source-italic; underline: $source-underline; reverse: $source-reverse }
Panel::row.temp       { fg: $temp-fg;       bg: $temp-bg; bold: $temp-bold; dim: $temp-dim; italic: $temp-italic; underline: $temp-underline; reverse: $temp-reverse }
Panel::row.symlink    { fg: $symlink-fg;    bg: $symlink-bg; bold: $symlink-bold; dim: $symlink-dim; italic: $symlink-italic; underline: $symlink-underline; reverse: $symlink-reverse }
Panel::row.stale-link { fg: $stale-link-fg; bg: $stale-link-bg; bold: $stale-link-bold; dim: $stale-link-dim; italic: $stale-link-italic; underline: $stale-link-underline; reverse: $stale-link-reverse }
Panel::row.device     { fg: $device-fg;     bg: $device-bg; bold: $device-bold; dim: $device-dim; italic: $device-italic; underline: $device-underline; reverse: $device-reverse }
Panel::row.special    { fg: $special-fg;    bg: $special-bg; bold: $special-bold; dim: $special-dim; italic: $special-italic; underline: $special-underline; reverse: $special-reverse }

/* The git letter at the end of a name in a work tree (navigator.lib.system.gitstatus):
   not DN's, which knew no git.  Under the cursor bar it takes the row's colours. */
Panel::mark.modified   { fg: $vcs-modified-fg; bg: $vcs-modified-bg; bold: $vcs-modified-bold; dim: $vcs-modified-dim; italic: $vcs-modified-italic; underline: $vcs-modified-underline; reverse: $vcs-modified-reverse }
Panel::mark.added      { fg: $vcs-added-fg; bg: $vcs-added-bg; bold: $vcs-added-bold; dim: $vcs-added-dim; italic: $vcs-added-italic; underline: $vcs-added-underline; reverse: $vcs-added-reverse }
Panel::mark.deleted    { fg: $vcs-deleted-fg; bg: $vcs-deleted-bg; bold: $vcs-deleted-bold; dim: $vcs-deleted-dim; italic: $vcs-deleted-italic; underline: $vcs-deleted-underline; reverse: $vcs-deleted-reverse }
Panel::mark.renamed    { fg: $vcs-renamed-fg; bg: $vcs-renamed-bg; bold: $vcs-renamed-bold; dim: $vcs-renamed-dim; italic: $vcs-renamed-italic; underline: $vcs-renamed-underline; reverse: $vcs-renamed-reverse }
Panel::mark.untracked  { fg: $vcs-untracked-fg; bg: $vcs-untracked-bg; bold: $vcs-untracked-bold; dim: $vcs-untracked-dim; italic: $vcs-untracked-italic; underline: $vcs-untracked-underline; reverse: $vcs-untracked-reverse }
Panel::mark.ignored    { fg: $vcs-ignored-fg; bg: $vcs-ignored-bg; bold: $vcs-ignored-bold; dim: $vcs-ignored-dim; italic: $vcs-ignored-italic; underline: $vcs-ignored-underline; reverse: $vcs-ignored-reverse }
Panel::mark.conflict   { fg: $vcs-conflict-fg; bg: $vcs-conflict-bg; bold: $vcs-conflict-bold; dim: $vcs-conflict-dim; italic: $vcs-conflict-italic; underline: $vcs-conflict-underline; reverse: $vcs-conflict-reverse }

Panel::row:selected  { fg: $cursor-fg; bg: $cursor-bg; bold: $cursor-bold; dim: $cursor-dim; italic: $cursor-italic; underline: $cursor-underline; reverse: $cursor-reverse }

/* A tagged entry (Insert): `[87] Selected text', and under the cursor `[89]
   Selected cursor' -- the C3 and C5 of `TFilePanel.Draw', which overrode the
   directory highlight as these override `.directory'. `bold: false' because
   `.directory' names it and the per-property cascade would otherwise carry
   it across. The cursor one wins on specificity, a class and a state. */
Panel::row.marked          { fg: $marked-fg; bg: $marked-bg; bold: $marked-bold; dim: $marked-dim; italic: $marked-italic; underline: $marked-underline; reverse: $marked-reverse }
Panel::row.marked:selected { fg: $marked-cursor-fg; bg: $marked-cursor-bg; bold: $marked-cursor-bold; dim: $marked-cursor-dim; italic: $marked-cursor-italic; underline: $marked-cursor-underline; reverse: $marked-cursor-reverse }

/* An entry Ctrl+X or Ctrl+C left waiting for Ctrl+V (a departure, as the
   keys are): faded to be moved, italic to be copied, over whatever colour
   the row has -- after `.marked', so a tagged one shows it too. The cursor
   bar keeps its own colours; the gutter's sign marks it there. */
Panel::row.clip-cut  { dim: true }
Panel::row.clip-copy { italic: true }
/* A departure: in Miller columns (Alt+F12), the entry a column's next column
   lists, while another column has the keyboard: the row's own colours turned
   round, a bar that is not the cursor's, and one a monochrome terminal draws. */
Panel::row.trail     { reverse: true }

/* The detailed and list modes (Ctrl+Y): the column titles over them, `[165]
   Column title', and the rules between their columns in the frame's own
   colours, so a rule and the tees joining it to the frame read as one line.
   A departure: DN drew them in `[86] List divider', which is left inert. */
Panel::heading       { fg: $column-title-fg; bg: $column-title-bg; bold: $column-title-bold; dim: $column-title-dim; italic: $column-title-italic; underline: $column-title-underline; reverse: $column-title-reverse }
Panel::divider       { fg: $panel-fg; bg: $panel-bg; bold: $panel-bold; dim: $panel-dim; italic: $panel-italic; underline: $panel-underline; reverse: $panel-reverse }
/* The info lines under the listing (TInfoView): [119]-[125]. */
Panel::current-file           { fg: $info-current-file-fg; bg: $info-current-file-bg; bold: $info-current-file-bold; dim: $info-current-file-dim; italic: $info-current-file-italic; underline: $info-current-file-underline; reverse: $info-current-file-reverse }
Panel::selected-files         { fg: $info-selected-text-fg; bg: $info-selected-text-bg; bold: $info-selected-text-bold; dim: $info-selected-text-dim; italic: $info-selected-text-italic; underline: $info-selected-text-underline; reverse: $info-selected-text-reverse }
Panel::selected-files-numbers { fg: $info-selected-numbers-fg; bg: $info-selected-numbers-bg; bold: $info-selected-numbers-bold; dim: $info-selected-numbers-dim; italic: $info-selected-numbers-italic; underline: $info-selected-numbers-underline; reverse: $info-selected-numbers-reverse }
/* Inside an archive, Current file's second line, `Packed: Ratio:': DN drew it
   in the selection line's colours ($0302), its labels bright. */
Panel::packed                 { fg: $info-selected-text-fg; bg: $info-selected-text-bg; bold: $info-selected-text-bold; dim: $info-selected-text-dim; italic: $info-selected-text-italic; underline: $info-selected-text-underline; reverse: $info-selected-text-reverse }
Panel::packed-numbers         { fg: $info-selected-numbers-fg; bg: $info-selected-numbers-bg; bold: $info-selected-numbers-bold; dim: $info-selected-numbers-dim; italic: $info-selected-numbers-italic; underline: $info-selected-numbers-underline; reverse: $info-selected-numbers-reverse }
Panel::totals             { fg: $info-totals-text-fg; bg: $info-totals-text-bg; bold: $info-totals-text-bold; dim: $info-totals-text-dim; italic: $info-totals-text-italic; underline: $info-totals-text-underline; reverse: $info-totals-text-reverse }
Panel::totals-numbers     { fg: $info-totals-numbers-fg; bg: $info-totals-numbers-bg; bold: $info-totals-numbers-bold; dim: $info-totals-numbers-dim; italic: $info-totals-numbers-italic; underline: $info-totals-numbers-underline; reverse: $info-totals-numbers-reverse }
Panel::free-space         { fg: $info-free-space-text-fg; bg: $info-free-space-text-bg; bold: $info-free-space-text-bold; dim: $info-free-space-text-dim; italic: $info-free-space-text-italic; underline: $info-free-space-text-underline; reverse: $info-free-space-text-reverse }
Panel::free-space-numbers { fg: $info-free-space-numbers-fg; bg: $info-free-space-numbers-bg; bold: $info-free-space-numbers-bold; dim: $info-free-space-numbers-dim; italic: $info-free-space-numbers-italic; underline: $info-free-space-numbers-underline; reverse: $info-free-space-numbers-reverse }

/* The directory tree a panel becomes (Ctrl+T): the File Manager group's own
   tree slots, [94] to [101].  The lines and the ground are *Normal tree*, the
   names *Normal nodes*; the cursor is *Selected node* while the tree has the
   keyboard and *Selected passive* while it has not -- TTreeView.Draw's C3
   against C6 -- and the two rows under it are *Info box*.  Framed like a
   panel, since it stands where one stood. */
DirectoryTree                        { fg: $tree-normal-tree-fg; bg: $tree-normal-tree-bg; border: single; bold: $tree-normal-tree-bold; dim: $tree-normal-tree-dim; italic: $tree-normal-tree-italic; underline: $tree-normal-tree-underline; reverse: $tree-normal-tree-reverse }
DirectoryTree:focused                { border: double }
DirectoryTree::node                  { fg: $tree-normal-nodes-fg; bg: $tree-normal-nodes-bg; bold: $tree-normal-nodes-bold; dim: $tree-normal-nodes-dim; italic: $tree-normal-nodes-italic; underline: $tree-normal-nodes-underline; reverse: $tree-normal-nodes-reverse }
DirectoryTree::node:selected         { fg: $tree-selected-passive-fg; bg: $tree-selected-passive-bg; bold: $tree-selected-passive-bold; dim: $tree-selected-passive-dim; italic: $tree-selected-passive-italic; underline: $tree-selected-passive-underline; reverse: $tree-selected-passive-reverse }
DirectoryTree:focused::node:selected { fg: $tree-selected-node-fg; bg: $tree-selected-node-bg; bold: $tree-selected-node-bold; dim: $tree-selected-node-dim; italic: $tree-selected-node-italic; underline: $tree-selected-node-underline; reverse: $tree-selected-node-reverse }
DirectoryTree::info                  { fg: $tree-info-box-fg; bg: $tree-info-box-bg; bold: $tree-info-box-bold; dim: $tree-info-box-dim; italic: $tree-info-box-italic; underline: $tree-info-box-underline; reverse: $tree-info-box-reverse }

/* The quick view a panel becomes (Ctrl+Q): THFileViewer takes CHViewer,
   which is CDoubleWindow's 13 and 14 -- the File Manager group's *Quick View*
   text, [92] and [93].  Framed and titled like a panel, since it stands where
   one stood; its scroll bar is the panel's. */
InfoPanel                            { fg: $panel-fg; bg: $panel-bg; border: single; bold: $panel-bold; dim: $panel-dim; italic: $panel-italic; underline: $panel-underline; reverse: $panel-reverse }
InfoPanel:focused                    { border: double }
InfoPanel::title                     { fg: $title-fg; bg: $title-bg; bold: $title-bold; dim: $title-dim; italic: $title-italic; underline: $title-underline; reverse: $title-reverse }
InfoPanel::highlight                 { fg: $directory-fg; bg: $panel-bg; bold: $directory-bold; dim: $directory-dim; italic: $directory-italic; underline: $directory-underline; reverse: $directory-reverse }
QuickViewer                          { fg: $panel-fg; bg: $panel-bg; border: single; bold: $panel-bold; dim: $panel-dim; italic: $panel-italic; underline: $panel-underline; reverse: $panel-reverse }
QuickViewer:focus_within             { border: double }
QuickViewer::title                   { fg: $title-fg; bg: $title-bg; bold: $title-bold; dim: $title-dim; italic: $title-italic; underline: $title-underline; reverse: $title-reverse }
QuickViewer:focus_within::title      { fg: $active-title-fg; bg: $active-title-bg; bold: $active-title-bold; dim: $active-title-dim; italic: $active-title-italic; underline: $active-title-underline; reverse: $active-title-reverse }
QuickViewer FileViewer               { fg: $quick-view-normal-text-fg; bg: $quick-view-normal-text-bg; bold: $quick-view-normal-text-bold; dim: $quick-view-normal-text-dim; italic: $quick-view-normal-text-italic; underline: $quick-view-normal-text-underline; reverse: $quick-view-normal-text-reverse }
QuickViewer FileViewer::selected     { fg: $quick-view-selected-text-fg; bg: $quick-view-selected-text-bg; bold: $quick-view-selected-text-bold; dim: $quick-view-selected-text-dim; italic: $quick-view-selected-text-italic; underline: $quick-view-selected-text-underline; reverse: $quick-view-selected-text-reverse }

/* One palette entry, two bars: Turbo Vision gives `TMenuView' and
   `TStatusLine' the same six colours (MENUS.PAS), and DOS Navigator never
   split them. Hence `$bar-' rather than a name that claims otherwise. */
MenuBar, MenuBox                      { fg: $bar-fg; bg: $bar-bg; bold: $bar-bold; dim: $bar-dim; italic: $bar-italic; underline: $bar-underline; reverse: $bar-reverse }
MenuBar::hotkey, MenuBox::hotkey      { fg: $bar-key-fg; bg: $bar-key-bg; bold: $bar-key-bold; dim: $bar-key-dim; italic: $bar-key-italic; underline: $bar-key-underline; reverse: $bar-key-reverse }
MenuBar::item:selected,
MenuBox::item:selected                { fg: $bar-selected-fg; bg: $bar-selected-bg; bold: $bar-selected-bold; dim: $bar-selected-dim; italic: $bar-selected-italic; underline: $bar-selected-underline; reverse: $bar-selected-reverse }
MenuBar::hotkey:selected,
MenuBox::hotkey:selected              { fg: $bar-selected-key-fg; bg: $bar-selected-key-bg; bold: $bar-selected-key-bold; dim: $bar-selected-key-dim; italic: $bar-selected-key-italic; underline: $bar-selected-key-underline; reverse: $bar-selected-key-reverse }
/* A disabled entry is greyed whole, its marked letter included: Turbo
   Vision draws it with one colour pair, [3] or [6], for both halves. */
MenuBar::item:disabled, MenuBar::hotkey:disabled,
MenuBox::item:disabled, MenuBox::hotkey:disabled
                                      { fg: $bar-disabled-fg; bg: $bar-disabled-bg; bold: $bar-disabled-bold; dim: $bar-disabled-dim; italic: $bar-disabled-italic; underline: $bar-disabled-underline; reverse: $bar-disabled-reverse }
MenuBar::item:selected:disabled, MenuBar::hotkey:selected:disabled,
MenuBox::item:selected:disabled, MenuBox::hotkey:selected:disabled
                                      { fg: $bar-selected-disabled-fg; bg: $bar-selected-disabled-bg; bold: $bar-selected-disabled-bold; dim: $bar-selected-disabled-dim; italic: $bar-selected-disabled-italic; underline: $bar-selected-disabled-underline; reverse: $bar-selected-disabled-reverse }

/* Not DN's: the window strip is the menu bar's, its numbers marked as the
   menus' letters are and the top window's chip as the bar's selected entry. */
WindowStrip::chip                     { fg: $bar-fg; bg: $bar-bg; bold: $bar-bold; dim: $bar-dim; italic: $bar-italic; underline: $bar-underline; reverse: $bar-reverse }
WindowStrip::number                   { fg: $bar-key-fg; bg: $bar-key-bg; bold: $bar-key-bold; dim: $bar-key-dim; italic: $bar-key-italic; underline: $bar-key-underline; reverse: $bar-key-reverse }
WindowStrip::chip:selected            { fg: $bar-selected-fg; bg: $bar-selected-bg; bold: $bar-selected-bold; dim: $bar-selected-dim; italic: $bar-selected-italic; underline: $bar-selected-underline; reverse: $bar-selected-reverse }
WindowStrip::number:selected          { fg: $bar-selected-key-fg; bg: $bar-selected-key-bg; bold: $bar-selected-key-bold; dim: $bar-selected-key-dim; italic: $bar-selected-key-italic; underline: $bar-selected-key-underline; reverse: $bar-selected-key-reverse }

/* DOS Navigator's Colors dialog names slot [1] "Timer": it is the clock's
   colour first, and the background (CBackground) shares it. */
Clock { fg: $desktop-fg; bg: $desktop-bg; bold: $desktop-bold; dim: $desktop-dim; italic: $desktop-italic; underline: $desktop-underline; reverse: $desktop-reverse }

KeyBar      { fg: $bar-fg; bg: $bar-bg; bold: $bar-bold; dim: $bar-dim; italic: $bar-italic; underline: $bar-underline; reverse: $bar-reverse }
KeyBar::key { fg: $bar-key-fg; bg: $bar-key-bg; bold: $bar-key-bold; dim: $bar-key-dim; italic: $bar-key-italic; underline: $bar-key-underline; reverse: $bar-key-reverse }
/* A command that cannot run: slot [3], "Disabled -- CMenuView, CStatusLine".
   Turbo Vision greys the whole item, its key included, so the key takes it
   too -- and wins over the rule above by being the more specific. */
KeyBar::label:disabled,
KeyBar::key:disabled { fg: $bar-disabled-fg; bg: $bar-disabled-bg; bold: $bar-disabled-bold; dim: $bar-disabled-dim; italic: $bar-disabled-italic; underline: $bar-disabled-underline; reverse: $bar-disabled-reverse }
/* A tooltip (navkit's Tooltip) -- not DN's, which had none: the key bar's
   colours, so every theme has them without a slot of its own. */
Tooltip { fg: $bar-fg; bg: $bar-bg; bold: $bar-bold; dim: $bar-dim; italic: $bar-italic; underline: $bar-underline; reverse: $bar-reverse }
Tooltip::key { fg: $bar-key-fg; bg: $bar-key-bg; bold: $bar-key-bold; dim: $bar-key-dim; italic: $bar-key-italic; underline: $bar-key-underline; reverse: $bar-key-reverse }

/*
 * The widget library, bound to the slots DOS Navigator's Colors dialog
 * already names.  Every variable below has been carried in all eleven themes
 * since `tools/palconv.py' transcribed them, and was inert until there were
 * widgets to spend it on -- so what follows is a transcription rather than a
 * palette anybody chose.  `[NN]' is the slot number the theme files annotate.
 *
 * The rules live here rather than with the library, because `$dialog-*' is
 * *this application's* theme vocabulary: navml must not depend on the file
 * manager, and a library sheet naming these would not parse without a
 * Navigator palette behind it.  What navml ships instead is the contract --
 * which parts and which states each widget paints, declared on the classes.
 */

Modal                 { fg: $dialog-frame-background-fg; bg: $dialog-frame-background-bg; bold: $dialog-frame-background-bold; dim: $dialog-frame-background-dim; italic: $dialog-frame-background-italic; underline: $dialog-frame-background-underline; reverse: $dialog-frame-background-reverse }
Modal::title          { fg: $dialog-frame-background-fg; bg: $dialog-frame-background-bg; bold: $dialog-frame-background-bold; dim: $dialog-frame-background-dim; italic: $dialog-frame-background-italic; underline: $dialog-frame-background-underline; reverse: $dialog-frame-background-reverse }
/* DN's ``dlFC_Total`` on the copy box's bottom frame: the frame's own colours, as its title. */
Modal StaticText#frame-total {  fg: $dialog-frame-background-fg; bg: $dialog-frame-background-bg; bold: $dialog-frame-background-bold; dim: $dialog-frame-background-dim; italic: $dialog-frame-background-italic; underline: $dialog-frame-background-underline; reverse: $dialog-frame-background-reverse }
Modal::icon           { fg: $dialog-frame-icons-fg;      bg: $dialog-frame-icons-bg; bold: $dialog-frame-icons-bold; dim: $dialog-frame-icons-dim; italic: $dialog-frame-icons-italic; underline: $dialog-frame-icons-underline; reverse: $dialog-frame-icons-reverse }

StaticText            { fg: $dialog-static-text-fg;      bg: $dialog-static-text-bg; bold: $dialog-static-text-bold; dim: $dialog-static-text-dim; italic: $dialog-static-text-italic; underline: $dialog-static-text-underline; reverse: $dialog-static-text-reverse }
/* An ofFramed view's frame is drawn in the dialog's own colours, its caption a label's. */
GroupBox              { fg: $dialog-frame-background-fg; bg: $dialog-frame-background-bg; border: single; bold: $dialog-frame-background-bold; dim: $dialog-frame-background-dim; italic: $dialog-frame-background-italic; underline: $dialog-frame-background-underline; reverse: $dialog-frame-background-reverse }
GroupBox::title       { fg: $dialog-label-normal-fg;     bg: $dialog-label-normal-bg; bold: $dialog-label-normal-bold; dim: $dialog-label-normal-dim; italic: $dialog-label-normal-italic; underline: $dialog-label-normal-underline; reverse: $dialog-label-normal-reverse }
GroupBox::shortcut    { fg: $dialog-label-shortcut-fg;   bg: $dialog-label-shortcut-bg; bold: $dialog-label-shortcut-bold; dim: $dialog-label-shortcut-dim; italic: $dialog-label-shortcut-italic; underline: $dialog-label-shortcut-underline; reverse: $dialog-label-shortcut-reverse }
/* A tabbed dialog's strip: the tabs' boxes and baseline are the frame's, a
 * caption a label's and the current one a selected label's, the scrolling
 * arrows the frame's icons -- no slot of DN's was ever a tab. */
TabView               { fg: $dialog-frame-background-fg; bg: $dialog-frame-background-bg; bold: $dialog-frame-background-bold; dim: $dialog-frame-background-dim; italic: $dialog-frame-background-italic; underline: $dialog-frame-background-underline; reverse: $dialog-frame-background-reverse }
TabView::tab          { fg: $dialog-label-normal-fg;     bg: $dialog-label-normal-bg; bold: $dialog-label-normal-bold; dim: $dialog-label-normal-dim; italic: $dialog-label-normal-italic; underline: $dialog-label-normal-underline; reverse: $dialog-label-normal-reverse }
TabView::selected     { fg: $dialog-label-selected-fg;   bg: $dialog-label-selected-bg; bold: $dialog-label-selected-bold; dim: $dialog-label-selected-dim; italic: $dialog-label-selected-italic; underline: $dialog-label-selected-underline; reverse: $dialog-label-selected-reverse }
/* The strip with the keyboard: its current tab as a focused button is. */
TabView:focused::selected { fg: $dialog-button-selected-fg;  bg: $dialog-button-selected-bg; bold: $dialog-button-selected-bold; dim: $dialog-button-selected-dim; italic: $dialog-button-selected-italic; underline: $dialog-button-selected-underline; reverse: $dialog-button-selected-reverse }
/* Simple tabs' current caption, which has no box or mark to set it apart: a
 * button's background, and a focused button's while the strip has the keyboard. */
TabView::current      { fg: $dialog-button-normal-fg;    bg: $dialog-button-normal-bg; bold: $dialog-button-normal-bold; dim: $dialog-button-normal-dim; italic: $dialog-button-normal-italic; underline: $dialog-button-normal-underline; reverse: $dialog-button-normal-reverse }
TabView:focused::current { fg: $dialog-button-selected-fg;  bg: $dialog-button-selected-bg; bold: $dialog-button-selected-bold; dim: $dialog-button-selected-dim; italic: $dialog-button-selected-italic; underline: $dialog-button-selected-underline; reverse: $dialog-button-selected-reverse }
TabView::arrow        { fg: $dialog-frame-icons-fg;      bg: $dialog-frame-icons-bg; bold: $dialog-frame-icons-bold; dim: $dialog-frame-icons-dim; italic: $dialog-frame-icons-italic; underline: $dialog-frame-icons-underline; reverse: $dialog-frame-icons-reverse }

/* A gauge in `TWhileView''s colour, which is its lines' colour: `GetColor(7)'
 * of `CDialog', and `CGrayDialog' maps entry 7 to [38] *Label normal*, not to
 * [37].  `█' is the foreground and `▒' the foreground's shade over the
 * background -- black and, to the eye, dark grey in DEFAULT.PAL.  Without a
 * rule the bar inherited the dialog frame's white. */
ProgressBar           { fg: $dialog-label-normal-fg;     bg: $dialog-label-normal-bg; bold: $dialog-label-normal-bold; dim: $dialog-label-normal-dim; italic: $dialog-label-normal-italic; underline: $dialog-label-normal-underline; reverse: $dialog-label-normal-reverse }
/* A spinner beside a box's message turns in the message's colour. */
Spinner               { fg: $dialog-static-text-fg;      bg: $dialog-static-text-bg; bold: $dialog-static-text-bold; dim: $dialog-static-text-dim; italic: $dialog-static-text-italic; underline: $dialog-static-text-underline; reverse: $dialog-static-text-reverse }

Label                 { fg: $dialog-label-normal-fg;     bg: $dialog-label-normal-bg; bold: $dialog-label-normal-bold; dim: $dialog-label-normal-dim; italic: $dialog-label-normal-italic; underline: $dialog-label-normal-underline; reverse: $dialog-label-normal-reverse }
Label:selected        { fg: $dialog-label-selected-fg;   bg: $dialog-label-selected-bg; bold: $dialog-label-selected-bold; dim: $dialog-label-selected-dim; italic: $dialog-label-selected-italic; underline: $dialog-label-selected-underline; reverse: $dialog-label-selected-reverse }
/* `bg' as well as `fg' on the two shortcut rules below, because `mono' gives
 * a shortcut a different background from an ordinary caption and the other
 * ten do not.  Naming only `fg' would read correctly in ten themes. */
Label::shortcut       { fg: $dialog-label-shortcut-fg;   bg: $dialog-label-shortcut-bg; bold: $dialog-label-shortcut-bold; dim: $dialog-label-shortcut-dim; italic: $dialog-label-shortcut-italic; underline: $dialog-label-shortcut-underline; reverse: $dialog-label-shortcut-reverse }

/* The drop shadow a window, a dialog or a menu casts (Widget.shadow): Turbo
   Vision's ShadowAttr, $08, as a navkit constant, which DN's Colors dialog
   never offered.  `$shadow' is that in every DOS theme, and lets a light
   theme cast a soft one.  It must come before `Button::shadow': a button's
   shadow is a part of the same name, the two selectors weigh the same, and
   the later rule wins a tie -- placed after it, this painted every button's
   shadow in the drop shadow's dark grey on black. */
Widget::shadow         { fg: $shadow-fg; bg: $shadow-bg }

/* The text cursor's colour, the terminal's own cursor painted with OSC 12
   (Widget.caret_color): `$caret', yellow in the DOS themes and the accent in
   the modern ones.  A departure, asked for: DOS's cursor took the colour of
   the cell under it, and a modern terminal's thin bar is lost in text unless
   it stands out.  Only `fg' counts; `default' leaves the terminal's colour. */
Widget::caret          { fg: $caret-fg }

Button                { fg: $dialog-button-normal-fg;    bg: $dialog-button-normal-bg; bold: $dialog-button-normal-bold; dim: $dialog-button-normal-dim; italic: $dialog-button-normal-italic; underline: $dialog-button-normal-underline; reverse: $dialog-button-normal-reverse }
Button:am_default     { fg: $dialog-button-default-fg;   bg: $dialog-button-default-bg; bold: $dialog-button-default-bold; dim: $dialog-button-default-dim; italic: $dialog-button-default-italic; underline: $dialog-button-default-underline; reverse: $dialog-button-default-reverse }
Button:focused        { fg: $dialog-button-selected-fg;  bg: $dialog-button-selected-bg; bold: $dialog-button-selected-bold; dim: $dialog-button-selected-dim; italic: $dialog-button-selected-italic; underline: $dialog-button-selected-underline; reverse: $dialog-button-selected-reverse }
Button:inert          { fg: $dialog-button-disabled-fg;  bg: $dialog-button-disabled-bg; bold: $dialog-button-disabled-bold; dim: $dialog-button-disabled-dim; italic: $dialog-button-disabled-italic; underline: $dialog-button-disabled-underline; reverse: $dialog-button-disabled-reverse }
Button::shadow        { fg: $dialog-button-shadow-fg;    bg: $dialog-button-shadow-bg; bold: $dialog-button-shadow-bold; dim: $dialog-button-shadow-dim; italic: $dialog-button-shadow-italic; underline: $dialog-button-shadow-underline; reverse: $dialog-button-shadow-reverse }
/* The caption is a StaticText, and the StaticText rule above would give it
 * the dialog's static-text colours over the button's own, so it repeats the
 * button's four rules -- one more type in each selector, so these win. */
Button StaticText            { fg: $dialog-button-normal-fg;    bg: $dialog-button-normal-bg; bold: $dialog-button-normal-bold; dim: $dialog-button-normal-dim; italic: $dialog-button-normal-italic; underline: $dialog-button-normal-underline; reverse: $dialog-button-normal-reverse }
Button:am_default StaticText { fg: $dialog-button-default-fg;   bg: $dialog-button-default-bg; bold: $dialog-button-default-bold; dim: $dialog-button-default-dim; italic: $dialog-button-default-italic; underline: $dialog-button-default-underline; reverse: $dialog-button-default-reverse }
Button:focused StaticText    { fg: $dialog-button-selected-fg;  bg: $dialog-button-selected-bg; bold: $dialog-button-selected-bold; dim: $dialog-button-selected-dim; italic: $dialog-button-selected-italic; underline: $dialog-button-selected-underline; reverse: $dialog-button-selected-reverse }
Button:inert StaticText      { fg: $dialog-button-disabled-fg;  bg: $dialog-button-disabled-bg; bold: $dialog-button-disabled-bold; dim: $dialog-button-disabled-dim; italic: $dialog-button-disabled-italic; underline: $dialog-button-disabled-underline; reverse: $dialog-button-disabled-reverse }
/* The marked letter needs only its foreground: it takes its background from
 * whichever caption rule above won, which is the per-property cascade doing
 * exactly what it is for. */
Button StaticText::shortcut         { fg: $dialog-button-shortcut-fg; bold: $dialog-button-shortcut-bold; dim: $dialog-button-shortcut-dim; italic: $dialog-button-shortcut-italic; underline: $dialog-button-shortcut-underline; reverse: $dialog-button-shortcut-reverse }
Button:am_default StaticText::shortcut { fg: $dialog-shortcut-default-fg; bold: $dialog-shortcut-default-bold; dim: $dialog-shortcut-default-dim; italic: $dialog-shortcut-default-italic; underline: $dialog-shortcut-default-underline; reverse: $dialog-shortcut-default-reverse }
Button:focused StaticText::shortcut { fg: $dialog-shortcut-selected-fg; bold: $dialog-shortcut-selected-bold; dim: $dialog-shortcut-selected-dim; italic: $dialog-shortcut-selected-italic; underline: $dialog-shortcut-selected-underline; reverse: $dialog-shortcut-selected-reverse }

/* The error box (ErrorDialog) is red: `$error-dialog', a departure -- DN's
   `mfError' box kept the grey dialog palette and only said *Error* in its
   title.  Its frame, title and text are white on red, the frame icons
   yellow; the buttons keep a dialog's own colours, their shadows black on
   the red (`$error-dialog-shadow').  The two texts are named by id, so a button's caption -- also a
   StaticText -- keeps its rule above.  The traceback is styled further down
   with the editor's highlighting. */
ErrorDialog,
ErrorDialog::title,
ErrorDialog StaticText#summary,
ErrorDialog StaticText#logged  { fg: $error-dialog-fg; bg: $error-dialog-bg; bold: $error-dialog-bold; dim: $error-dialog-dim; italic: $error-dialog-italic; underline: $error-dialog-underline; reverse: $error-dialog-reverse }
ErrorDialog::icon              { fg: $error-dialog-icons-fg; bg: $error-dialog-icons-bg; bold: $error-dialog-icons-bold; dim: $error-dialog-icons-dim; italic: $error-dialog-icons-italic; underline: $error-dialog-icons-underline; reverse: $error-dialog-icons-reverse }
ErrorDialog Button::shadow     { fg: $error-dialog-shadow-fg; bg: $error-dialog-shadow-bg; bold: $error-dialog-shadow-bold; dim: $error-dialog-shadow-dim; italic: $error-dialog-shadow-italic; underline: $error-dialog-shadow-underline; reverse: $error-dialog-shadow-reverse }

/* F1 Help (HelpWindow, HelpViewer): THelpWindow's palette, CHelpWindow --
   application slots the Colors dialog never listed, so the five `$help-*'
   entries are CHelpColor's defaults: black on cyan text, the frame and the
   highlights bright white, a link yellow, the one Enter follows yellow on
   blue.  DN's HiLite marked what the .hlp source set apart; here it is what
   Markdown sets apart -- a heading, strong text, a key or a name in
   backticks, a table's head.  A code block is the text's colour whole: the
   syntax colours were chosen for the editor's ground, not for this one.  A
   picture's cells carry their own colours and take none of these. */
HelpWindow,
HelpWindow::title              { fg: $help-frame-fg; bg: $help-frame-bg; bold: $help-frame-bold; dim: $help-frame-dim; italic: $help-frame-italic; underline: $help-frame-underline; reverse: $help-frame-reverse }
HelpWindow::icon               { fg: $help-frame-icons-fg; bg: $help-frame-icons-bg; bold: $help-frame-icons-bold; dim: $help-frame-icons-dim; italic: $help-frame-icons-italic; underline: $help-frame-icons-underline; reverse: $help-frame-icons-reverse }
HelpViewer                     { fg: $help-fg; bg: $help-bg; bold: $help-bold; dim: $help-dim; italic: $help-italic; underline: $help-underline; reverse: $help-reverse }
HelpViewer::selected           { fg: $help-selected-fg; bg: $help-selected-bg; bold: $help-selected-bold; dim: $help-selected-dim; italic: $help-selected-italic; underline: $help-selected-underline; reverse: $help-selected-reverse }
HelpViewer::md.heading,
HelpViewer::md.strong,
HelpViewer::md.code,
HelpViewer::md.th              { fg: $help-frame-fg; bold: $help-frame-bold; dim: $help-frame-dim; italic: $help-frame-italic; underline: $help-frame-underline; reverse: $help-frame-reverse }
HelpViewer::md.code.block      { fg: $help-fg; bold: $help-bold; dim: $help-dim; italic: $help-italic; underline: $help-underline; reverse: $help-reverse }
HelpViewer::md.link,
HelpViewer::md.image           { fg: $help-keyword-fg; bold: $help-keyword-bold; dim: $help-keyword-dim; italic: $help-keyword-italic; underline: $help-keyword-underline; reverse: $help-keyword-reverse }
HelpViewer::md.emph            { italic: true }
HelpViewer::md.strike          { dim: true }

/* DOS Navigator's CInputLine (#19#19#20#21) gives a passive and a focused line
 * the same slot, [50], and paints the selection in [51] whole.  Departure: a
 * focused line is drawn in [51], so the field being typed in stands out, and
 * its selection takes [50] whole instead -- mixing the two slots' colours drew
 * it black on black in some themes and invisible in others. */
InputLine             { fg: $dialog-input-normal-fg;     bg: $dialog-input-normal-bg; bold: $dialog-input-normal-bold; dim: $dialog-input-normal-dim; italic: $dialog-input-normal-italic; underline: $dialog-input-normal-underline; reverse: $dialog-input-normal-reverse }
InputLine:focused     { fg: $dialog-input-selected-fg;   bg: $dialog-input-selected-bg; bold: $dialog-input-selected-bold; dim: $dialog-input-selected-dim; italic: $dialog-input-selected-italic; underline: $dialog-input-selected-underline; reverse: $dialog-input-selected-reverse }
/* DN's THexLine, in the input line's colours: focused in [51] by the same
   departure as the line above it. */
HexLine               { fg: $dialog-input-normal-fg;     bg: $dialog-input-normal-bg; bold: $dialog-input-normal-bold; dim: $dialog-input-normal-dim; italic: $dialog-input-normal-italic; underline: $dialog-input-normal-underline; reverse: $dialog-input-normal-reverse }
HexLine:focused       { fg: $dialog-input-selected-fg;   bg: $dialog-input-selected-bg; bold: $dialog-input-selected-bold; dim: $dialog-input-selected-dim; italic: $dialog-input-selected-italic; underline: $dialog-input-selected-underline; reverse: $dialog-input-selected-reverse }
InputLine::selection  { fg: $dialog-input-selected-fg;   bg: $dialog-input-selected-bg; bold: $dialog-input-selected-bold; dim: $dialog-input-selected-dim; italic: $dialog-input-selected-italic; underline: $dialog-input-selected-underline; reverse: $dialog-input-selected-reverse }
InputLine:focused::selection { fg: $dialog-input-normal-fg;     bg: $dialog-input-normal-bg; bold: $dialog-input-normal-bold; dim: $dialog-input-normal-dim; italic: $dialog-input-normal-italic; underline: $dialog-input-normal-underline; reverse: $dialog-input-normal-reverse }
InputLine::arrow      { fg: $dialog-input-arrow-fg;      bg: $dialog-input-arrow-bg; bold: $dialog-input-arrow-bold; dim: $dialog-input-arrow-dim; italic: $dialog-input-arrow-italic; underline: $dialog-input-arrow-underline; reverse: $dialog-input-arrow-reverse }
/* Key bindings' *Press a key*: the key caught, drawn as a line being typed in. */
KeyCatcher            { fg: $dialog-input-selected-fg;   bg: $dialog-input-selected-bg; bold: $dialog-input-selected-bold; dim: $dialog-input-selected-dim; italic: $dialog-input-selected-italic; underline: $dialog-input-selected-underline; reverse: $dialog-input-selected-reverse }

/* A disabled control is greyed whole -- caption, marked letter, line, its
 * button and a cluster's items alike.  DOS Navigator's palette has no
 * disabled slot for any of them, only [44] Button disabled, so they all take
 * that one: in DN's own dialogs it is the dialog's grey with dark text, which
 * is what greyed out looks like on it.  A departure, since DN never disabled
 * a line; File Attributes' *User* is the one that needs it, for anyone but
 * root.  A cluster's item greyed alone (``enable_mask``, Turbo Vision's
 * ``EnableMask``) takes it too. */
Label:inert, Label:inert::shortcut,
InputLine:inert, InputLine:inert::arrow,
History:inert, History:inert::arrow,
Cluster:inert::item, Cluster:inert::mark, Cluster:inert::shortcut,
Cluster::item:disabled, Cluster::mark:disabled, Cluster::shortcut:disabled
                      { fg: $dialog-button-disabled-fg;  bg: $dialog-button-disabled-bg; bold: $dialog-button-disabled-bold; dim: $dialog-button-disabled-dim; italic: $dialog-button-disabled-italic; underline: $dialog-button-disabled-underline; reverse: $dialog-button-disabled-reverse }

/* The command line: DOS Navigator had no slot for it, `TCommandLine.Draw'
   writing the prompt in $0F and the text in $07, bright white and light grey
   on black, whatever the palette (CMDLINE.PAS).  So `$command-line' and
   `$command-line-prompt' are Navigator's own entries, those colours in every
   DOS theme, and a modern theme's to choose.  The selection is the line
   reversed, as it always was. */
CommandLine            { fg: $command-line-fg; bg: $command-line-bg }
CommandLine::prompt    { fg: $command-line-prompt-fg }
CommandLine::selection { fg: $command-line-bg; bg: $command-line-fg }

/* What a panel drag carries (drag.py): `TDragger.Draw' wrote $30, black on
   cyan, with no palette entry behind it -- so a literal here too. */
DragLabel              { fg: black; bg: cyan }

/* The screen savers (screen_saver.py): DN drew them in $07, light grey on
   black, its stars' bright ones in $0F -- no palette entry either. */
ScreenSaver            { fg: light_gray; bg: black }

/* The game's Info and Best boxes (TGameInfo): label colours, the numbers
   bright; the Best box in the clusters' colours, as Owner^.GetColor($1112). */
GameInfo::info         { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg; bold: $dialog-label-normal-bold; dim: $dialog-label-normal-dim; italic: $dialog-label-normal-italic; underline: $dialog-label-normal-underline; reverse: $dialog-label-normal-reverse }
GameInfo::info-bright  { fg: $dialog-label-selected-fg; bg: $dialog-label-selected-bg; bold: $dialog-label-selected-bold; dim: $dialog-label-selected-dim; italic: $dialog-label-selected-italic; underline: $dialog-label-selected-underline; reverse: $dialog-label-selected-reverse }
GameInfo::best         { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg; bold: $dialog-cluster-selected-bold; dim: $dialog-cluster-selected-dim; italic: $dialog-cluster-selected-italic; underline: $dialog-cluster-selected-underline; reverse: $dialog-cluster-selected-reverse }
GameInfo::best-bright  { fg: $dialog-cluster-shortcut-fg; bg: $dialog-cluster-shortcut-bg; bold: $dialog-cluster-shortcut-bold; dim: $dialog-cluster-shortcut-dim; italic: $dialog-cluster-shortcut-italic; underline: $dialog-cluster-shortcut-underline; reverse: $dialog-cluster-shortcut-reverse }

/* The calculator's pads and bits (not DN's): a pad's keys are buttons
   (PadButton, whose classes no other button has), with = in the default
   button's colours and the operators' captions in the shortcut letter's; the bits are static text, a set one in the clusters'
   bright, the one under the keyboard the input line's selection, and a bit
   past the word greyed as a disabled button is. */
Button.equals StaticText             { fg: $dialog-button-default-fg; bg: $dialog-button-default-bg; bold: $dialog-button-default-bold; dim: $dialog-button-default-dim; italic: $dialog-button-default-italic; underline: $dialog-button-default-underline; reverse: $dialog-button-default-reverse }
Button.equals                        { fg: $dialog-button-default-fg; bg: $dialog-button-default-bg; bold: $dialog-button-default-bold; dim: $dialog-button-default-dim; italic: $dialog-button-default-italic; underline: $dialog-button-default-underline; reverse: $dialog-button-default-reverse }
Button.operator StaticText           { fg: $dialog-button-shortcut-fg; bold: $dialog-button-shortcut-bold; dim: $dialog-button-shortcut-dim; italic: $dialog-button-shortcut-italic; underline: $dialog-button-shortcut-underline; reverse: $dialog-button-shortcut-reverse }
BitGrid                              { fg: $dialog-static-text-fg; bg: $dialog-static-text-bg; bold: $dialog-static-text-bold; dim: $dialog-static-text-dim; italic: $dialog-static-text-italic; underline: $dialog-static-text-underline; reverse: $dialog-static-text-reverse }
BitGrid::label                       { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg; bold: $dialog-label-normal-bold; dim: $dialog-label-normal-dim; italic: $dialog-label-normal-italic; underline: $dialog-label-normal-underline; reverse: $dialog-label-normal-reverse }
BitGrid::bit:set                     { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg; bold: $dialog-cluster-selected-bold; dim: $dialog-cluster-selected-dim; italic: $dialog-cluster-selected-italic; underline: $dialog-cluster-selected-underline; reverse: $dialog-cluster-selected-reverse }
BitGrid::bit:outside                 { fg: $dialog-button-disabled-fg; bg: $dialog-button-disabled-bg; bold: $dialog-button-disabled-bold; dim: $dialog-button-disabled-dim; italic: $dialog-button-disabled-italic; underline: $dialog-button-disabled-underline; reverse: $dialog-button-disabled-reverse }
BitGrid::bit:selected                { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg; bold: $dialog-input-selected-bold; dim: $dialog-input-selected-dim; italic: $dialog-input-selected-italic; underline: $dialog-input-selected-underline; reverse: $dialog-input-selected-reverse }

/* The menu bar's mark of operations in the background (job_mark.py): the
   bar's key colours, as the window strip's numbers; a segment whose work has
   a question waiting in the error box's white on red, as ROOT. */
JobMark                { fg: $bar-key-fg; bg: $bar-key-bg; bold: $bar-key-bold; dim: $bar-key-dim; italic: $bar-key-italic; underline: $bar-key-underline; reverse: $bar-key-reverse }
JobMark::job:asking    { fg: $error-dialog-fg; bg: $error-dialog-bg; bold: $error-dialog-bold; dim: $error-dialog-dim; italic: $error-dialog-italic; underline: $error-dialog-underline; reverse: $error-dialog-reverse }
/* A toast (navml's Toast): a passing word, in the tooltip's colours. */
Toast                  { fg: $bar-fg; bg: $bar-bg; bold: $bar-bold; dim: $bar-dim; italic: $bar-italic; underline: $bar-underline; reverse: $bar-reverse }
/* The trash can (trash_can.py): DN's CGrayWindow, the gray dialogs' family --
   its text in their static text, dragged in their frame icons' colour. */
/* The menu bar's >MACRO< while keys are recorded: the bar's key colours, as the
   window strip's numbers and the mark of work in the background. */
MacroMark              { fg: $bar-key-fg; bg: $bar-key-bg; bold: $bar-key-bold; dim: $bar-key-dim; italic: $bar-key-italic; underline: $bar-key-underline; reverse: $bar-key-reverse }
/* The menu bar's ROOT while root access is open: the error box's white on red. */
RootMark               { fg: $error-dialog-fg; bg: $error-dialog-bg; bold: $error-dialog-bold; dim: $error-dialog-dim; italic: $error-dialog-italic; underline: $error-dialog-underline; reverse: $error-dialog-reverse }
TrashCan               { fg: $dialog-static-text-fg; bg: $dialog-static-text-bg; bold: $dialog-static-text-bold; dim: $dialog-static-text-dim; italic: $dialog-static-text-italic; underline: $dialog-static-text-underline; reverse: $dialog-static-text-reverse }
TrashCan:dragging      { fg: $dialog-frame-icons-fg; bg: $dialog-frame-icons-bg; bold: $dialog-frame-icons-bold; dim: $dialog-frame-icons-dim; italic: $dialog-frame-icons-italic; underline: $dialog-frame-icons-underline; reverse: $dialog-frame-icons-reverse }
/* Interface's `Block Insert Cursor' (`ouiBlockInsertCursor'): on `Shell',
   which answers for the command line's caret.  Unticked, the terminal's own. */
Shell:block_insert { caret: block }
/* The history button, [53] and [54]; and the list it drops, which Turbo
   Vision's CHistoryWindow draws in the input line's own colours -- frame and
   rows [50], the selected row [51] -- with a scroll bar of its own, [55] and
   [56]. */
History                          { fg: $dialog-history-sides-fg;     bg: $dialog-history-sides-bg; bold: $dialog-history-sides-bold; dim: $dialog-history-sides-dim; italic: $dialog-history-sides-italic; underline: $dialog-history-sides-underline; reverse: $dialog-history-sides-reverse }
History::arrow                   { fg: $dialog-history-button-fg;    bg: $dialog-history-button-bg; bold: $dialog-history-button-bold; dim: $dialog-history-button-dim; italic: $dialog-history-button-italic; underline: $dialog-history-button-underline; reverse: $dialog-history-button-reverse }
HistoryList                      { fg: $dialog-input-normal-fg;      bg: $dialog-input-normal-bg; bold: $dialog-input-normal-bold; dim: $dialog-input-normal-dim; italic: $dialog-input-normal-italic; underline: $dialog-input-normal-underline; reverse: $dialog-input-normal-reverse }
HistoryList::row:selected        { fg: $dialog-input-selected-fg;    bg: $dialog-input-selected-bg; bold: $dialog-input-selected-bold; dim: $dialog-input-selected-dim; italic: $dialog-input-selected-italic; underline: $dialog-input-selected-underline; reverse: $dialog-input-selected-reverse }
HistoryList ScrollBar            { fg: $dialog-history-bar-page-fg;  bg: $dialog-history-bar-page-bg; bold: $dialog-history-bar-page-bold; dim: $dialog-history-bar-page-dim; italic: $dialog-history-bar-page-italic; underline: $dialog-history-bar-page-underline; reverse: $dialog-history-bar-page-reverse }
/* The calendar and the clock face a date or time line's button drops are its
   history list's kin, and take its colours: the line's own [50] for the frame
   and the days, [51] for the one under the cursor, and [52] Input arrow for
   what is not a value -- the month, its arrows, the weekdays, today.  No DN
   slot names them; neither existed.  Utilities > Calendar's window holds the
   same view and takes the same colours. */
CalendarView, TimePicker          { fg: $dialog-input-normal-fg;      bg: $dialog-input-normal-bg; bold: $dialog-input-normal-bold; dim: $dialog-input-normal-dim; italic: $dialog-input-normal-italic; underline: $dialog-input-normal-underline; reverse: $dialog-input-normal-reverse }
CalendarView::title, CalendarView::arrow,
CalendarView::weekday, TimePicker::arrow,
TimePicker::separator            { fg: $dialog-input-arrow-fg;       bg: $dialog-input-arrow-bg; bold: $dialog-input-arrow-bold; dim: $dialog-input-arrow-dim; italic: $dialog-input-arrow-italic; underline: $dialog-input-arrow-underline; reverse: $dialog-input-arrow-reverse }
CalendarView::day:today          { fg: $dialog-input-arrow-fg;       bg: $dialog-input-arrow-bg; bold: $dialog-input-arrow-bold; dim: $dialog-input-arrow-dim; italic: $dialog-input-arrow-italic; underline: $dialog-input-arrow-underline; reverse: $dialog-input-arrow-reverse }
CalendarView::day:selected,
CalendarView::title:selected,
TimePicker::value:selected       { fg: $dialog-input-selected-fg;    bg: $dialog-input-selected-bg; bold: $dialog-input-selected-bold; dim: $dialog-input-selected-dim; italic: $dialog-input-selected-italic; underline: $dialog-input-selected-underline; reverse: $dialog-input-selected-reverse }
/* Today keeps its mark under the cursor: the cursor's colours, underlined.
   Input arrow's colour on the cursor's ground mixed two slots, which some
   palettes make the same colour. */
CalendarView::day:selected:today { fg: $dialog-input-selected-fg;    bg: $dialog-input-selected-bg; bold: $dialog-input-selected-bold; dim: $dialog-input-selected-dim; italic: $dialog-input-selected-italic; underline: true; reverse: $dialog-input-selected-reverse }
HistoryList ScrollBar::arrow,
HistoryList ScrollBar::thumb     { fg: $dialog-history-bar-icons-fg; bg: $dialog-history-bar-icons-bg; bold: $dialog-history-bar-icons-bold; dim: $dialog-history-bar-icons-dim; italic: $dialog-history-bar-icons-italic; underline: $dialog-history-bar-icons-underline; reverse: $dialog-history-bar-icons-reverse }

CheckBoxes, RadioButtons     { fg: $dialog-cluster-normal-fg;   bg: $dialog-cluster-normal-bg; bold: $dialog-cluster-normal-bold; dim: $dialog-cluster-normal-dim; italic: $dialog-cluster-normal-italic; underline: $dialog-cluster-normal-underline; reverse: $dialog-cluster-normal-reverse }
CheckBoxes::item:selected,
RadioButtons::item:selected  { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg; bold: $dialog-cluster-selected-bold; dim: $dialog-cluster-selected-dim; italic: $dialog-cluster-selected-italic; underline: $dialog-cluster-selected-underline; reverse: $dialog-cluster-selected-reverse }
CheckBoxes::shortcut,
RadioButtons::shortcut       { fg: $dialog-cluster-shortcut-fg; bg: $dialog-cluster-shortcut-bg; bold: $dialog-cluster-shortcut-bold; dim: $dialog-cluster-shortcut-dim; italic: $dialog-cluster-shortcut-italic; underline: $dialog-cluster-shortcut-underline; reverse: $dialog-cluster-shortcut-reverse }

/*
 * A scrollbar and a list have *two* sets of slots in the original -- `[35-36]'
 * and `[57-60]' under Dialogs, `[83-84]' under File Manager -- because the
 * same widget is a different colour inside a dialog from inside the desktop.
 * So the dialog rules are scoped to a dialog, which is also what keeps them
 * off `Panel': a panel is a `ListViewer' now, a type selector matches by
 * class name over the whole MRO, and `ListViewer { }' would otherwise tie
 * with `Panel { }' on specificity and win on source order.
 *
 * Two slots for a scrollbar, not three: the arrows and the thumb share one.
 * They are separate parts here so a sheet that wants to tell them apart can,
 * and this one does not.
 */
ScrollBar                { fg: $scrollbar-page-fg;  bg: $scrollbar-page-bg; bold: $scrollbar-page-bold; dim: $scrollbar-page-dim; italic: $scrollbar-page-italic; underline: $scrollbar-page-underline; reverse: $scrollbar-page-reverse }
ScrollBar::arrow,
ScrollBar::thumb         { fg: $scrollbar-arrow-fg; bg: $scrollbar-arrow-bg; bold: $scrollbar-arrow-bold; dim: $scrollbar-arrow-dim; italic: $scrollbar-arrow-italic; underline: $scrollbar-arrow-underline; reverse: $scrollbar-arrow-reverse }

Modal ScrollBar          { fg: $dialog-scroll-bar-page-fg;  bg: $dialog-scroll-bar-page-bg; bold: $dialog-scroll-bar-page-bold; dim: $dialog-scroll-bar-page-dim; italic: $dialog-scroll-bar-page-italic; underline: $dialog-scroll-bar-page-underline; reverse: $dialog-scroll-bar-page-reverse }
Modal ScrollBar::arrow,
Modal ScrollBar::thumb   { fg: $dialog-scroll-bar-icons-fg; bg: $dialog-scroll-bar-icons-bg; bold: $dialog-scroll-bar-icons-bold; dim: $dialog-scroll-bar-icons-dim; italic: $dialog-scroll-bar-icons-italic; underline: $dialog-scroll-bar-icons-underline; reverse: $dialog-scroll-bar-icons-reverse }

Modal ListViewer             { fg: $dialog-list-normal-fg;     bg: $dialog-list-normal-bg; bold: $dialog-list-normal-bold; dim: $dialog-list-normal-dim; italic: $dialog-list-normal-italic; underline: $dialog-list-normal-underline; reverse: $dialog-list-normal-reverse }
Modal ListViewer::row:selected { fg: $dialog-list-focused-fg;  bg: $dialog-list-focused-bg; bold: $dialog-list-focused-bold; dim: $dialog-list-focused-dim; italic: $dialog-list-focused-italic; underline: $dialog-list-focused-underline; reverse: $dialog-list-focused-reverse }
Modal ListViewer::divider    { fg: $dialog-list-divider-fg;    bg: $dialog-list-divider-bg; bold: $dialog-list-divider-bold; dim: $dialog-list-divider-dim; italic: $dialog-list-divider-italic; underline: $dialog-list-divider-underline; reverse: $dialog-list-divider-reverse }
/* Options > Plugins > Catalogue, not DN's: its grid's titles as a dialog's labels, and each plugin's row by what it
   is here -- installed in the list's *selected* colours, as tagged items are (every theme makes them stand out), an
   update bold too, one with no release for this Navigator faint.  The cursor's rule after them, so it still wins. */
PluginCatalogueDialog CatalogueList::heading            { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg; bold: $dialog-label-normal-bold; dim: $dialog-label-normal-dim; italic: $dialog-label-normal-italic; underline: $dialog-label-normal-underline; reverse: $dialog-label-normal-reverse }
PluginCatalogueDialog CatalogueList::row.installed      { fg: $dialog-list-selected-fg; bg: $dialog-list-selected-bg; bold: $dialog-list-selected-bold; dim: $dialog-list-selected-dim; italic: $dialog-list-selected-italic; underline: $dialog-list-selected-underline; reverse: $dialog-list-selected-reverse }
PluginCatalogueDialog CatalogueList::row.update         { fg: $dialog-list-selected-fg; bg: $dialog-list-selected-bg; bold: true; dim: $dialog-list-selected-dim; italic: $dialog-list-selected-italic; underline: $dialog-list-selected-underline; reverse: $dialog-list-selected-reverse }
PluginCatalogueDialog CatalogueList::row.unavailable    { dim: true; italic: true }
PluginCatalogueDialog CatalogueList::row:selected       { fg: $dialog-list-focused-fg; bg: $dialog-list-focused-bg; bold: $dialog-list-focused-bold; dim: $dialog-list-focused-dim; italic: $dialog-list-focused-italic; underline: $dialog-list-focused-underline; reverse: $dialog-list-focused-reverse }
/* The Directory Tree window: TTreeWindow takes CTreeDialog, the dialog
   palette, so its frame is a dialog's and its tree the Dialogs group's Tree,
   [104] to [110], with the path and file count in the information pane [61].
   One class more specific than the panel tree's rules above, so it wins. */
TreeWindow                                     { fg: $dialog-frame-background-fg; bg: $dialog-frame-background-bg; bold: $dialog-frame-background-bold; dim: $dialog-frame-background-dim; italic: $dialog-frame-background-italic; underline: $dialog-frame-background-underline; reverse: $dialog-frame-background-reverse }
TreeWindow:active                              { fg: $dialog-frame-background-fg; bg: $dialog-frame-background-bg; bold: $dialog-frame-background-bold; dim: $dialog-frame-background-dim; italic: $dialog-frame-background-italic; underline: $dialog-frame-background-underline; reverse: $dialog-frame-background-reverse }
TreeWindow::title,
TreeWindow:active::title                       { fg: $dialog-frame-background-fg; bg: $dialog-frame-background-bg; bold: $dialog-frame-background-bold; dim: $dialog-frame-background-dim; italic: $dialog-frame-background-italic; underline: $dialog-frame-background-underline; reverse: $dialog-frame-background-reverse }
TreeWindow::icon                               { fg: $dialog-frame-icons-fg;      bg: $dialog-frame-icons-bg; bold: $dialog-frame-icons-bold; dim: $dialog-frame-icons-dim; italic: $dialog-frame-icons-italic; underline: $dialog-frame-icons-underline; reverse: $dialog-frame-icons-reverse }
TreeWindow DirectoryTree                       { fg: $dialog-tree-normal-tree-fg;      bg: $dialog-tree-normal-tree-bg; bold: $dialog-tree-normal-tree-bold; dim: $dialog-tree-normal-tree-dim; italic: $dialog-tree-normal-tree-italic; underline: $dialog-tree-normal-tree-underline; reverse: $dialog-tree-normal-tree-reverse }
TreeWindow DirectoryTree::node                 { fg: $dialog-tree-normal-nodes-fg;     bg: $dialog-tree-normal-nodes-bg; bold: $dialog-tree-normal-nodes-bold; dim: $dialog-tree-normal-nodes-dim; italic: $dialog-tree-normal-nodes-italic; underline: $dialog-tree-normal-nodes-underline; reverse: $dialog-tree-normal-nodes-reverse }
TreeWindow DirectoryTree::node:selected        { fg: $dialog-tree-selected-passive-fg; bg: $dialog-tree-selected-passive-bg; bold: $dialog-tree-selected-passive-bold; dim: $dialog-tree-selected-passive-dim; italic: $dialog-tree-selected-passive-italic; underline: $dialog-tree-selected-passive-underline; reverse: $dialog-tree-selected-passive-reverse }
TreeWindow DirectoryTree:focused::node:selected { fg: $dialog-tree-selected-node-fg;   bg: $dialog-tree-selected-node-bg; bold: $dialog-tree-selected-node-bold; dim: $dialog-tree-selected-node-dim; italic: $dialog-tree-selected-node-italic; underline: $dialog-tree-selected-node-underline; reverse: $dialog-tree-selected-node-reverse }
TreeWindow DirectoryTree::info                 { fg: $dialog-information-pane-fg;  bg: $dialog-information-pane-bg; bold: $dialog-information-pane-bold; dim: $dialog-information-pane-dim; italic: $dialog-information-pane-italic; underline: $dialog-information-pane-underline; reverse: $dialog-information-pane-reverse }
TreeWindow ScrollBar                           { fg: $dialog-scroll-bar-page-fg;  bg: $dialog-scroll-bar-page-bg; bold: $dialog-scroll-bar-page-bold; dim: $dialog-scroll-bar-page-dim; italic: $dialog-scroll-bar-page-italic; underline: $dialog-scroll-bar-page-underline; reverse: $dialog-scroll-bar-page-reverse }
TreeWindow ScrollBar::arrow,
TreeWindow ScrollBar::thumb                    { fg: $dialog-scroll-bar-icons-fg; bg: $dialog-scroll-bar-icons-bg; bold: $dialog-scroll-bar-icons-bold; dim: $dialog-scroll-bar-icons-dim; italic: $dialog-scroll-bar-icons-italic; underline: $dialog-scroll-bar-icons-underline; reverse: $dialog-scroll-bar-icons-reverse }

/* Disk > Volumes, not DN's: dressed as the Directory Tree window is, a
   dialog's frame [32] round a dialog's list [57] to [60], its column titles
   a dialog's label [42] as a list's caption is.  Tees and colours as above. */
VolumesWindow,
VolumesWindow:active                           { fg: $dialog-frame-background-fg; bg: $dialog-frame-background-bg; bold: $dialog-frame-background-bold; dim: $dialog-frame-background-dim; italic: $dialog-frame-background-italic; underline: $dialog-frame-background-underline; reverse: $dialog-frame-background-reverse }
VolumesWindow::title,
VolumesWindow:active::title                    { fg: $dialog-frame-background-fg; bg: $dialog-frame-background-bg; bold: $dialog-frame-background-bold; dim: $dialog-frame-background-dim; italic: $dialog-frame-background-italic; underline: $dialog-frame-background-underline; reverse: $dialog-frame-background-reverse }
VolumesWindow::icon                            { fg: $dialog-frame-icons-fg; bg: $dialog-frame-icons-bg; bold: $dialog-frame-icons-bold; dim: $dialog-frame-icons-dim; italic: $dialog-frame-icons-italic; underline: $dialog-frame-icons-underline; reverse: $dialog-frame-icons-reverse }
VolumesWindow VolumeList                       { fg: $dialog-list-normal-fg; bg: $dialog-list-normal-bg; bold: $dialog-list-normal-bold; dim: $dialog-list-normal-dim; italic: $dialog-list-normal-italic; underline: $dialog-list-normal-underline; reverse: $dialog-list-normal-reverse }
VolumesWindow VolumeList::row:selected         { fg: $dialog-list-focused-fg; bg: $dialog-list-focused-bg; bold: $dialog-list-focused-bold; dim: $dialog-list-focused-dim; italic: $dialog-list-focused-italic; underline: $dialog-list-focused-underline; reverse: $dialog-list-focused-reverse }
VolumesWindow VolumeList::divider              { fg: $dialog-list-divider-fg; bg: $dialog-list-divider-bg; bold: $dialog-list-divider-bold; dim: $dialog-list-divider-dim; italic: $dialog-list-divider-italic; underline: $dialog-list-divider-underline; reverse: $dialog-list-divider-reverse }
VolumesWindow VolumeList::heading              { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg; bold: $dialog-label-normal-bold; dim: $dialog-label-normal-dim; italic: $dialog-label-normal-italic; underline: $dialog-label-normal-underline; reverse: $dialog-label-normal-reverse }
VolumesWindow ScrollBar                        { fg: $dialog-scroll-bar-page-fg; bg: $dialog-scroll-bar-page-bg; bold: $dialog-scroll-bar-page-bold; dim: $dialog-scroll-bar-page-dim; italic: $dialog-scroll-bar-page-italic; underline: $dialog-scroll-bar-page-underline; reverse: $dialog-scroll-bar-page-reverse }
VolumesWindow ScrollBar::arrow,
VolumesWindow ScrollBar::thumb                 { fg: $dialog-scroll-bar-icons-fg; bg: $dialog-scroll-bar-icons-bg; bold: $dialog-scroll-bar-icons-bold; dim: $dialog-scroll-bar-icons-dim; italic: $dialog-scroll-bar-icons-italic; underline: $dialog-scroll-bar-icons-underline; reverse: $dialog-scroll-bar-icons-reverse }

/* Disk > Directory sizes, not DN's: dressed as Disk > Volumes is. */
UsageWindow,
UsageWindow:active                             { fg: $dialog-frame-background-fg; bg: $dialog-frame-background-bg; bold: $dialog-frame-background-bold; dim: $dialog-frame-background-dim; italic: $dialog-frame-background-italic; underline: $dialog-frame-background-underline; reverse: $dialog-frame-background-reverse }
UsageWindow::title,
UsageWindow:active::title                      { fg: $dialog-frame-background-fg; bg: $dialog-frame-background-bg; bold: $dialog-frame-background-bold; dim: $dialog-frame-background-dim; italic: $dialog-frame-background-italic; underline: $dialog-frame-background-underline; reverse: $dialog-frame-background-reverse }
UsageWindow::icon                              { fg: $dialog-frame-icons-fg; bg: $dialog-frame-icons-bg; bold: $dialog-frame-icons-bold; dim: $dialog-frame-icons-dim; italic: $dialog-frame-icons-italic; underline: $dialog-frame-icons-underline; reverse: $dialog-frame-icons-reverse }
UsageWindow UsageList                          { fg: $dialog-list-normal-fg; bg: $dialog-list-normal-bg; bold: $dialog-list-normal-bold; dim: $dialog-list-normal-dim; italic: $dialog-list-normal-italic; underline: $dialog-list-normal-underline; reverse: $dialog-list-normal-reverse }
UsageWindow UsageList::row:selected            { fg: $dialog-list-focused-fg; bg: $dialog-list-focused-bg; bold: $dialog-list-focused-bold; dim: $dialog-list-focused-dim; italic: $dialog-list-focused-italic; underline: $dialog-list-focused-underline; reverse: $dialog-list-focused-reverse }
UsageWindow UsageList::divider                 { fg: $dialog-list-divider-fg; bg: $dialog-list-divider-bg; bold: $dialog-list-divider-bold; dim: $dialog-list-divider-dim; italic: $dialog-list-divider-italic; underline: $dialog-list-divider-underline; reverse: $dialog-list-divider-reverse }
UsageWindow UsageList::heading                 { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg; bold: $dialog-label-normal-bold; dim: $dialog-label-normal-dim; italic: $dialog-label-normal-italic; underline: $dialog-label-normal-underline; reverse: $dialog-label-normal-reverse }
UsageWindow ScrollBar                          { fg: $dialog-scroll-bar-page-fg; bg: $dialog-scroll-bar-page-bg; bold: $dialog-scroll-bar-page-bold; dim: $dialog-scroll-bar-page-dim; italic: $dialog-scroll-bar-page-italic; underline: $dialog-scroll-bar-page-underline; reverse: $dialog-scroll-bar-page-reverse }
UsageWindow ScrollBar::arrow,
UsageWindow ScrollBar::thumb                   { fg: $dialog-scroll-bar-icons-fg; bg: $dialog-scroll-bar-icons-bg; bold: $dialog-scroll-bar-icons-bold; dim: $dialog-scroll-bar-icons-dim; italic: $dialog-scroll-bar-icons-italic; underline: $dialog-scroll-bar-icons-underline; reverse: $dialog-scroll-bar-icons-reverse }

/* Utilities > Process list, not DN's: dressed as Disk > Volumes is.  The
   kernel's own threads and zombies are dim, as a cut file is; a stopped
   process italic; in a filtered tree, a parent shown only for a match's
   sake (.context) dim too. */
ProcessWindow,
ProcessWindow:active                             { fg: $dialog-frame-background-fg; bg: $dialog-frame-background-bg; bold: $dialog-frame-background-bold; dim: $dialog-frame-background-dim; italic: $dialog-frame-background-italic; underline: $dialog-frame-background-underline; reverse: $dialog-frame-background-reverse }
ProcessWindow::title,
ProcessWindow:active::title                      { fg: $dialog-frame-background-fg; bg: $dialog-frame-background-bg; bold: $dialog-frame-background-bold; dim: $dialog-frame-background-dim; italic: $dialog-frame-background-italic; underline: $dialog-frame-background-underline; reverse: $dialog-frame-background-reverse }
ProcessWindow::icon                              { fg: $dialog-frame-icons-fg; bg: $dialog-frame-icons-bg; bold: $dialog-frame-icons-bold; dim: $dialog-frame-icons-dim; italic: $dialog-frame-icons-italic; underline: $dialog-frame-icons-underline; reverse: $dialog-frame-icons-reverse }
ProcessWindow ProcessList                          { fg: $dialog-list-normal-fg; bg: $dialog-list-normal-bg; bold: $dialog-list-normal-bold; dim: $dialog-list-normal-dim; italic: $dialog-list-normal-italic; underline: $dialog-list-normal-underline; reverse: $dialog-list-normal-reverse }
ProcessWindow ProcessList::row:selected            { fg: $dialog-list-focused-fg; bg: $dialog-list-focused-bg; bold: $dialog-list-focused-bold; dim: $dialog-list-focused-dim; italic: $dialog-list-focused-italic; underline: $dialog-list-focused-underline; reverse: $dialog-list-focused-reverse }
ProcessWindow ProcessList::divider                 { fg: $dialog-list-divider-fg; bg: $dialog-list-divider-bg; bold: $dialog-list-divider-bold; dim: $dialog-list-divider-dim; italic: $dialog-list-divider-italic; underline: $dialog-list-divider-underline; reverse: $dialog-list-divider-reverse }
ProcessWindow ProcessList::heading                 { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg; bold: $dialog-label-normal-bold; dim: $dialog-label-normal-dim; italic: $dialog-label-normal-italic; underline: $dialog-label-normal-underline; reverse: $dialog-label-normal-reverse }
ProcessWindow ScrollBar                          { fg: $dialog-scroll-bar-page-fg; bg: $dialog-scroll-bar-page-bg; bold: $dialog-scroll-bar-page-bold; dim: $dialog-scroll-bar-page-dim; italic: $dialog-scroll-bar-page-italic; underline: $dialog-scroll-bar-page-underline; reverse: $dialog-scroll-bar-page-reverse }
ProcessWindow ScrollBar::arrow,
ProcessWindow ScrollBar::thumb                   { fg: $dialog-scroll-bar-icons-fg; bg: $dialog-scroll-bar-icons-bg; bold: $dialog-scroll-bar-icons-bold; dim: $dialog-scroll-bar-icons-dim; italic: $dialog-scroll-bar-icons-italic; underline: $dialog-scroll-bar-icons-underline; reverse: $dialog-scroll-bar-icons-reverse }
ProcessWindow ProcessList::row.kernel          { dim: true }
ProcessWindow ProcessList::row.zombie          { dim: true }
ProcessWindow ProcessList::row.stopped         { italic: true }
ProcessWindow ProcessList::row.context         { dim: true }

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

/* Utilities > System monitor, not DN's: a dialog's frame as Process list's,
   round boxes of static text as System Information's -- DN's gauge, drawn in
   the static text's colour.  A processor or a memory line at 90% or more is
   in the label shortcut's colour, a sensor at its chip's high limit too, and
   one at its critical limit in the error box's. */
MonitorWindow,
MonitorWindow:active                             { fg: $dialog-frame-background-fg; bg: $dialog-frame-background-bg; bold: $dialog-frame-background-bold; dim: $dialog-frame-background-dim; italic: $dialog-frame-background-italic; underline: $dialog-frame-background-underline; reverse: $dialog-frame-background-reverse }
MonitorWindow::title,
MonitorWindow:active::title                      { fg: $dialog-frame-background-fg; bg: $dialog-frame-background-bg; bold: $dialog-frame-background-bold; dim: $dialog-frame-background-dim; italic: $dialog-frame-background-italic; underline: $dialog-frame-background-underline; reverse: $dialog-frame-background-reverse }
MonitorWindow::icon                              { fg: $dialog-frame-icons-fg; bg: $dialog-frame-icons-bg; bold: $dialog-frame-icons-bold; dim: $dialog-frame-icons-dim; italic: $dialog-frame-icons-italic; underline: $dialog-frame-icons-underline; reverse: $dialog-frame-icons-reverse }
MonitorWindow CpuMeters,
MonitorWindow MemoryMeters,
MonitorWindow SensorList,
MonitorWindow CpuMeters::done                    { fg: $dialog-static-text-fg; bg: $dialog-static-text-bg; bold: $dialog-static-text-bold; dim: $dialog-static-text-dim; italic: $dialog-static-text-italic; underline: $dialog-static-text-underline; reverse: $dialog-static-text-reverse }
MonitorWindow MemoryMeters::done,
MonitorWindow SensorList::row                    { fg: $dialog-static-text-fg; bg: $dialog-static-text-bg; bold: $dialog-static-text-bold; dim: $dialog-static-text-dim; italic: $dialog-static-text-italic; underline: $dialog-static-text-underline; reverse: $dialog-static-text-reverse }
MonitorWindow CpuMeters::done.busy,
MonitorWindow MemoryMeters::done.busy,
MonitorWindow SensorList::row.warm               { fg: $dialog-label-shortcut-fg; bg: $dialog-label-shortcut-bg; bold: $dialog-label-shortcut-bold; dim: $dialog-label-shortcut-dim; italic: $dialog-label-shortcut-italic; underline: $dialog-label-shortcut-underline; reverse: $dialog-label-shortcut-reverse }
MonitorWindow SensorList::row.hot                { fg: $error-dialog-fg; bg: $error-dialog-bg; bold: $error-dialog-bold; dim: $error-dialog-dim; italic: $error-dialog-italic; underline: $error-dialog-underline; reverse: $error-dialog-reverse }
MonitorWindow SensorList::heading                { fg: $dialog-label-selected-fg; bg: $dialog-label-selected-bg; bold: $dialog-label-selected-bold; dim: $dialog-label-selected-dim; italic: $dialog-label-selected-italic; underline: $dialog-label-selected-underline; reverse: $dialog-label-selected-reverse }
MonitorWindow ScrollBar                          { fg: $dialog-scroll-bar-page-fg; bg: $dialog-scroll-bar-page-bg; bold: $dialog-scroll-bar-page-bold; dim: $dialog-scroll-bar-page-dim; italic: $dialog-scroll-bar-page-italic; underline: $dialog-scroll-bar-page-underline; reverse: $dialog-scroll-bar-page-reverse }
MonitorWindow ScrollBar::arrow,
MonitorWindow ScrollBar::thumb                   { fg: $dialog-scroll-bar-icons-fg; bg: $dialog-scroll-bar-icons-bg; bold: $dialog-scroll-bar-icons-bold; dim: $dialog-scroll-bar-icons-dim; italic: $dialog-scroll-bar-icons-italic; underline: $dialog-scroll-bar-icons-underline; reverse: $dialog-scroll-bar-icons-reverse }

/* Compare directories' Synchronize window, not DN's: a dialog's frame as
   Disk > Volumes', round a file panel's rows -- Normal text [85], the cursor
   [88], the column titles [165] -- so a row's status colours it as a file
   type colours a panel's row: Navigator's sync-* aliases, of DN's Custom
   slots, on the panel's ground. */
SyncWindow,
SyncWindow:active                              { fg: $dialog-frame-background-fg; bg: $dialog-frame-background-bg; bold: $dialog-frame-background-bold; dim: $dialog-frame-background-dim; italic: $dialog-frame-background-italic; underline: $dialog-frame-background-underline; reverse: $dialog-frame-background-reverse }
SyncWindow::title,
SyncWindow:active::title                       { fg: $dialog-frame-background-fg; bg: $dialog-frame-background-bg; bold: $dialog-frame-background-bold; dim: $dialog-frame-background-dim; italic: $dialog-frame-background-italic; underline: $dialog-frame-background-underline; reverse: $dialog-frame-background-reverse }
SyncWindow::icon                               { fg: $dialog-frame-icons-fg; bg: $dialog-frame-icons-bg; bold: $dialog-frame-icons-bold; dim: $dialog-frame-icons-dim; italic: $dialog-frame-icons-italic; underline: $dialog-frame-icons-underline; reverse: $dialog-frame-icons-reverse }
SyncWindow SyncList                            { fg: $panel-fg; bg: $panel-bg; bold: $panel-bold; dim: $panel-dim; italic: $panel-italic; underline: $panel-underline; reverse: $panel-reverse }
SyncWindow SyncList::row.only                  { fg: $sync-new-fg; bg: $sync-new-bg; bold: $sync-new-bold; dim: $sync-new-dim; italic: $sync-new-italic; underline: $sync-new-underline; reverse: $sync-new-reverse }
SyncWindow SyncList::row.differs               { fg: $sync-changed-fg; bg: $sync-changed-bg; bold: $sync-changed-bold; dim: $sync-changed-dim; italic: $sync-changed-italic; underline: $sync-changed-underline; reverse: $sync-changed-reverse }
SyncWindow SyncList::row.same                  { fg: $sync-same-fg; bg: $sync-same-bg; bold: $sync-same-bold; dim: $sync-same-dim; italic: $sync-same-italic; underline: $sync-same-underline; reverse: $sync-same-reverse }
SyncWindow SyncList::row.conflict              { fg: $sync-conflict-fg; bg: $sync-conflict-bg; bold: $sync-conflict-bold; dim: $sync-conflict-dim; italic: $sync-conflict-italic; underline: $sync-conflict-underline; reverse: $sync-conflict-reverse }
SyncWindow SyncList::row:selected              { fg: $cursor-fg; bg: $cursor-bg; bold: $cursor-bold; dim: $cursor-dim; italic: $cursor-italic; underline: $cursor-underline; reverse: $cursor-reverse }
SyncWindow SyncList::divider                   { fg: $panel-fg; bg: $panel-bg; bold: $panel-bold; dim: $panel-dim; italic: $panel-italic; underline: $panel-underline; reverse: $panel-reverse }
SyncWindow SyncList::heading                   { fg: $column-title-fg; bg: $column-title-bg; bold: $column-title-bold; dim: $column-title-dim; italic: $column-title-italic; underline: $column-title-underline; reverse: $column-title-reverse }
SyncWindow SyncList::error                     { fg: $panel-fg; bg: $panel-bg; bold: $panel-bold; dim: $panel-dim; italic: $panel-italic; underline: $panel-underline; reverse: $panel-reverse }
SyncWindow ScrollBar                           { fg: $dialog-scroll-bar-page-fg; bg: $dialog-scroll-bar-page-bg; bold: $dialog-scroll-bar-page-bold; dim: $dialog-scroll-bar-page-dim; italic: $dialog-scroll-bar-page-italic; underline: $dialog-scroll-bar-page-underline; reverse: $dialog-scroll-bar-page-reverse }
SyncWindow ScrollBar::arrow,
SyncWindow ScrollBar::thumb                    { fg: $dialog-scroll-bar-icons-fg; bg: $dialog-scroll-bar-icons-bg; bold: $dialog-scroll-bar-icons-bold; dim: $dialog-scroll-bar-icons-dim; italic: $dialog-scroll-bar-icons-italic; underline: $dialog-scroll-bar-icons-underline; reverse: $dialog-scroll-bar-icons-reverse }

/* The file viewer: TFileWindow takes CViewWindow, the File Viewer group
   [112] to [118] -- its frame, its scroll bar (TViewScroll, through
   CScrollBar), the text and a search hit.  TViewInfo draws over the bottom
   frame in GetColor(2), the active frame's colour. */
FileWindow                                     { fg: $viewer-frame-passive-fg; bg: $viewer-frame-passive-bg; bold: $viewer-frame-passive-bold; dim: $viewer-frame-passive-dim; italic: $viewer-frame-passive-italic; underline: $viewer-frame-passive-underline; reverse: $viewer-frame-passive-reverse }
FileWindow:active                              { fg: $viewer-frame-active-fg;  bg: $viewer-frame-active-bg; bold: $viewer-frame-active-bold; dim: $viewer-frame-active-dim; italic: $viewer-frame-active-italic; underline: $viewer-frame-active-underline; reverse: $viewer-frame-active-reverse }
FileWindow::title                              { fg: $viewer-frame-passive-fg; bg: $viewer-frame-passive-bg; bold: $viewer-frame-passive-bold; dim: $viewer-frame-passive-dim; italic: $viewer-frame-passive-italic; underline: $viewer-frame-passive-underline; reverse: $viewer-frame-passive-reverse }
FileWindow:active::title                       { fg: $viewer-frame-active-fg;  bg: $viewer-frame-active-bg; bold: $viewer-frame-active-bold; dim: $viewer-frame-active-dim; italic: $viewer-frame-active-italic; underline: $viewer-frame-active-underline; reverse: $viewer-frame-active-reverse }
FileWindow::icon                               { fg: $viewer-frame-icons-fg;   bg: $viewer-frame-icons-bg; bold: $viewer-frame-icons-bold; dim: $viewer-frame-icons-dim; italic: $viewer-frame-icons-italic; underline: $viewer-frame-icons-underline; reverse: $viewer-frame-icons-reverse }
FileWindow StaticText#info,
FileWindow StaticText.rendered                 { fg: $viewer-frame-active-fg;  bg: $viewer-frame-active-bg; bold: $viewer-frame-active-bold; dim: $viewer-frame-active-dim; italic: $viewer-frame-active-italic; underline: $viewer-frame-active-underline; reverse: $viewer-frame-active-reverse }
/* A departure: View > Markup view's {Markdown} or {HTML} after the info line, struck
   through while it is off; in the info line's colours, above. */
FileWindow StaticText.rendered.off             { strike: true }
/* A departure: the option strip, as the editor's. */
FileWindow OptionStrip                         { fg: $viewer-frame-active-fg;  bg: $viewer-frame-active-bg; bold: $viewer-frame-active-bold; dim: $viewer-frame-active-dim; italic: $viewer-frame-active-italic; underline: $viewer-frame-active-underline; reverse: $viewer-frame-active-reverse }
FileWindow OptionStrip::item:checked           { reverse: true }
FileWindow OptionStrip::item:disabled          { dim: true }
FileWindow ScrollBar                           { fg: $viewer-scroll-bar-page-fg;  bg: $viewer-scroll-bar-page-bg; bold: $viewer-scroll-bar-page-bold; dim: $viewer-scroll-bar-page-dim; italic: $viewer-scroll-bar-page-italic; underline: $viewer-scroll-bar-page-underline; reverse: $viewer-scroll-bar-page-reverse }
FileWindow ScrollBar::arrow,
FileWindow ScrollBar::thumb                    { fg: $viewer-scroll-bar-icons-fg; bg: $viewer-scroll-bar-icons-bg; bold: $viewer-scroll-bar-icons-bold; dim: $viewer-scroll-bar-icons-dim; italic: $viewer-scroll-bar-icons-italic; underline: $viewer-scroll-bar-icons-underline; reverse: $viewer-scroll-bar-icons-reverse }
FileViewer                                     { fg: $viewer-normal-text-fg;   bg: $viewer-normal-text-bg; bold: $viewer-normal-text-bold; dim: $viewer-normal-text-dim; italic: $viewer-normal-text-italic; underline: $viewer-normal-text-underline; reverse: $viewer-normal-text-reverse }
FileViewer::selected                           { fg: $viewer-selected-text-fg; bg: $viewer-selected-text-bg; bold: $viewer-selected-text-bold; dim: $viewer-selected-text-dim; italic: $viewer-selected-text-italic; underline: $viewer-selected-text-underline; reverse: $viewer-selected-text-reverse }
/* A byte typed over in hex and not stored yet (a departure: DN marked none), in
   the colour Compare files gives a changed line, so every theme has one. */
FileViewer::changed                            { fg: $diff-changed-fg; bold: $diff-changed-bold; dim: $diff-changed-dim; italic: $diff-changed-italic; underline: $diff-changed-underline; reverse: $diff-changed-reverse }
/* View > Filter lines (a departure): each line's number in the comments'
   colour, the cursor's number as selected text, and what matched in the
   heading colour -- existing variables only, so every theme has them. */
FileViewer::lines.number                       { fg: $viewer-comments-fg }
FileViewer::lines.cursor                       { fg: $viewer-selected-text-fg; bg: $viewer-selected-text-bg; bold: $viewer-selected-text-bold; reverse: $viewer-selected-text-reverse }
FileViewer::lines.match                        { fg: $viewer-heading-fg; bold: true }

/* F3's structured view (a departure): dressed as the viewer it replaces --
   its frame, its text, the selected text for the cursor's key -- and each
   value in the colour the viewer's syntax highlighting gives its kind. */
StructWindow                                   { fg: $viewer-frame-passive-fg; bg: $viewer-frame-passive-bg; bold: $viewer-frame-passive-bold; dim: $viewer-frame-passive-dim; italic: $viewer-frame-passive-italic; underline: $viewer-frame-passive-underline; reverse: $viewer-frame-passive-reverse }
StructWindow:active                            { fg: $viewer-frame-active-fg;  bg: $viewer-frame-active-bg; bold: $viewer-frame-active-bold; dim: $viewer-frame-active-dim; italic: $viewer-frame-active-italic; underline: $viewer-frame-active-underline; reverse: $viewer-frame-active-reverse }
StructWindow::title                            { fg: $viewer-frame-passive-fg; bg: $viewer-frame-passive-bg; bold: $viewer-frame-passive-bold; dim: $viewer-frame-passive-dim; italic: $viewer-frame-passive-italic; underline: $viewer-frame-passive-underline; reverse: $viewer-frame-passive-reverse }
StructWindow:active::title                     { fg: $viewer-frame-active-fg;  bg: $viewer-frame-active-bg; bold: $viewer-frame-active-bold; dim: $viewer-frame-active-dim; italic: $viewer-frame-active-italic; underline: $viewer-frame-active-underline; reverse: $viewer-frame-active-reverse }
StructWindow::icon                             { fg: $viewer-frame-icons-fg;   bg: $viewer-frame-icons-bg; bold: $viewer-frame-icons-bold; dim: $viewer-frame-icons-dim; italic: $viewer-frame-icons-italic; underline: $viewer-frame-icons-underline; reverse: $viewer-frame-icons-reverse }
StructWindow ScrollBar                         { fg: $viewer-scroll-bar-page-fg;  bg: $viewer-scroll-bar-page-bg; bold: $viewer-scroll-bar-page-bold; dim: $viewer-scroll-bar-page-dim; italic: $viewer-scroll-bar-page-italic; underline: $viewer-scroll-bar-page-underline; reverse: $viewer-scroll-bar-page-reverse }
StructWindow ScrollBar::arrow,
StructWindow ScrollBar::thumb                  { fg: $viewer-scroll-bar-icons-fg; bg: $viewer-scroll-bar-icons-bg; bold: $viewer-scroll-bar-icons-bold; dim: $viewer-scroll-bar-icons-dim; italic: $viewer-scroll-bar-icons-italic; underline: $viewer-scroll-bar-icons-underline; reverse: $viewer-scroll-bar-icons-reverse }
DataTree                                       { fg: $viewer-comments-fg; bg: $viewer-normal-text-bg }
DataTree::node                                 { fg: $viewer-normal-text-fg; bg: $viewer-normal-text-bg; bold: $viewer-normal-text-bold }
DataTree::node:selected                        { fg: $viewer-selected-text-fg; bg: $viewer-selected-text-bg; bold: $viewer-selected-text-bold; dim: $viewer-selected-text-dim; italic: $viewer-selected-text-italic; underline: $viewer-selected-text-underline; reverse: $viewer-selected-text-reverse }
DataTree::punct,
DataTree::count                                { fg: $viewer-symbols-fg; bg: $viewer-normal-text-bg }
DataTree::string                               { fg: $viewer-strings-fg; bg: $viewer-normal-text-bg }
DataTree::number,
DataTree::date                                 { fg: $viewer-numbers-fg; bg: $viewer-normal-text-bg }
DataTree::bool,
DataTree::null,
DataTree::tagged                               { fg: $viewer-keyword-fg; bg: $viewer-normal-text-bg }
DataTree::info                                 { fg: $viewer-frame-active-fg;  bg: $viewer-frame-active-bg; bold: $viewer-frame-active-bold; dim: $viewer-frame-active-dim; italic: $viewer-frame-active-italic; underline: $viewer-frame-active-underline; reverse: $viewer-frame-active-reverse }

/* File > Compare files, not DN's: dressed as the viewer is, its window the
   File Viewer group's frame, its text the viewer's Normal text [117], the
   paths over the columns its active frame, the current difference's marks
   its Selected text [118].  A line added, removed or changed is drawn in its
   own colour on the viewer's ground: Navigator's diff-* aliases, of the
   Highlight slots the viewer's syntax colours use. */
DiffWindow                                     { fg: $viewer-frame-passive-fg; bg: $viewer-frame-passive-bg; bold: $viewer-frame-passive-bold; dim: $viewer-frame-passive-dim; italic: $viewer-frame-passive-italic; underline: $viewer-frame-passive-underline; reverse: $viewer-frame-passive-reverse }
DiffWindow:active                              { fg: $viewer-frame-active-fg; bg: $viewer-frame-active-bg; bold: $viewer-frame-active-bold; dim: $viewer-frame-active-dim; italic: $viewer-frame-active-italic; underline: $viewer-frame-active-underline; reverse: $viewer-frame-active-reverse }
DiffWindow::title                              { fg: $viewer-frame-passive-fg; bg: $viewer-frame-passive-bg; bold: $viewer-frame-passive-bold; dim: $viewer-frame-passive-dim; italic: $viewer-frame-passive-italic; underline: $viewer-frame-passive-underline; reverse: $viewer-frame-passive-reverse }
DiffWindow:active::title                       { fg: $viewer-frame-active-fg; bg: $viewer-frame-active-bg; bold: $viewer-frame-active-bold; dim: $viewer-frame-active-dim; italic: $viewer-frame-active-italic; underline: $viewer-frame-active-underline; reverse: $viewer-frame-active-reverse }
DiffWindow::icon                               { fg: $viewer-frame-icons-fg; bg: $viewer-frame-icons-bg; bold: $viewer-frame-icons-bold; dim: $viewer-frame-icons-dim; italic: $viewer-frame-icons-italic; underline: $viewer-frame-icons-underline; reverse: $viewer-frame-icons-reverse }
DiffWindow StaticText#info                     { fg: $viewer-frame-active-fg; bg: $viewer-frame-active-bg; bold: $viewer-frame-active-bold; dim: $viewer-frame-active-dim; italic: $viewer-frame-active-italic; underline: $viewer-frame-active-underline; reverse: $viewer-frame-active-reverse }
DiffWindow ScrollBar                           { fg: $viewer-scroll-bar-page-fg; bg: $viewer-scroll-bar-page-bg; bold: $viewer-scroll-bar-page-bold; dim: $viewer-scroll-bar-page-dim; italic: $viewer-scroll-bar-page-italic; underline: $viewer-scroll-bar-page-underline; reverse: $viewer-scroll-bar-page-reverse }
DiffWindow ScrollBar::arrow,
DiffWindow ScrollBar::thumb                    { fg: $viewer-scroll-bar-icons-fg; bg: $viewer-scroll-bar-icons-bg; bold: $viewer-scroll-bar-icons-bold; dim: $viewer-scroll-bar-icons-dim; italic: $viewer-scroll-bar-icons-italic; underline: $viewer-scroll-bar-icons-underline; reverse: $viewer-scroll-bar-icons-reverse }
DiffView                                       { fg: $viewer-normal-text-fg; bg: $viewer-normal-text-bg; bold: $viewer-normal-text-bold; dim: $viewer-normal-text-dim; italic: $viewer-normal-text-italic; underline: $viewer-normal-text-underline; reverse: $viewer-normal-text-reverse }
DiffView::heading                              { fg: $viewer-frame-active-fg; bg: $viewer-frame-active-bg; bold: $viewer-frame-active-bold; dim: $viewer-frame-active-dim; italic: $viewer-frame-active-italic; underline: $viewer-frame-active-underline; reverse: $viewer-frame-active-reverse }
DiffView::divider                              { fg: $viewer-normal-text-fg; bg: $viewer-normal-text-bg; bold: $viewer-normal-text-bold; dim: $viewer-normal-text-dim; italic: $viewer-normal-text-italic; underline: $viewer-normal-text-underline; reverse: $viewer-normal-text-reverse }
DiffView::line.added                           { fg: $diff-added-fg; bold: $diff-added-bold; dim: $diff-added-dim; italic: $diff-added-italic; underline: $diff-added-underline; reverse: $diff-added-reverse }
DiffView::line.removed                         { fg: $diff-removed-fg; bold: $diff-removed-bold; dim: $diff-removed-dim; italic: $diff-removed-italic; underline: $diff-removed-underline; reverse: $diff-removed-reverse }
DiffView::line.changed                         { fg: $diff-changed-fg; bold: $diff-changed-bold; dim: $diff-changed-dim; italic: $diff-changed-italic; underline: $diff-changed-underline; reverse: $diff-changed-reverse }
DiffView::filler                               { dim: true }
DiffView::mark.current                         { fg: $viewer-selected-text-fg; bg: $viewer-selected-text-bg; bold: $viewer-selected-text-bold; dim: $viewer-selected-text-dim; italic: $viewer-selected-text-italic; underline: $viewer-selected-text-underline; reverse: $viewer-selected-text-reverse }
/* Replace in files' box (ReplaceQuery): its changed lines coloured as
   Compare files colours its own, on the viewer's background. */
/* The command palette (Alt+Shift+P): a dialog's list, the letters typed lit
   as a label's shortcut is (underlined
   under the cursor bar, whose colours they keep), the keys in the divider's colour, and a command
   that cannot run here greyed as a disabled button is. */
CommandList::match                             { fg: $dialog-label-shortcut-fg; bold: $dialog-label-shortcut-bold; dim: $dialog-label-shortcut-dim; italic: $dialog-label-shortcut-italic; underline: $dialog-label-shortcut-underline; reverse: $dialog-label-shortcut-reverse }
CommandList::match:selected                    { fg: $dialog-list-focused-fg; bg: $dialog-list-focused-bg; bold: $dialog-list-focused-bold; dim: $dialog-list-focused-dim; italic: $dialog-list-focused-italic; underline: true; reverse: $dialog-list-focused-reverse }
CommandList::key                               { fg: $dialog-list-divider-fg; bold: $dialog-list-divider-bold; dim: $dialog-list-divider-dim; italic: $dialog-list-divider-italic; underline: $dialog-list-divider-underline; reverse: $dialog-list-divider-reverse }
CommandList::key:selected                      { fg: $dialog-list-focused-fg; bg: $dialog-list-focused-bg; bold: $dialog-list-focused-bold; dim: $dialog-list-focused-dim; italic: $dialog-list-focused-italic; underline: $dialog-list-focused-underline; reverse: $dialog-list-focused-reverse }
CommandList::row.disabled                      { fg: $dialog-button-disabled-fg; bold: $dialog-button-disabled-bold; dim: $dialog-button-disabled-dim; italic: $dialog-button-disabled-italic; underline: $dialog-button-disabled-underline; reverse: $dialog-button-disabled-reverse }
ChangeList                                     { fg: $viewer-normal-text-fg; bg: $viewer-normal-text-bg; bold: $viewer-normal-text-bold; dim: $viewer-normal-text-dim; italic: $viewer-normal-text-italic; underline: $viewer-normal-text-underline; reverse: $viewer-normal-text-reverse }
ChangeList::line.added                         { fg: $diff-added-fg; bold: $diff-added-bold; dim: $diff-added-dim; italic: $diff-added-italic; underline: $diff-added-underline; reverse: $diff-added-reverse }
ChangeList::line.removed                       { fg: $diff-removed-fg; bold: $diff-removed-bold; dim: $diff-removed-dim; italic: $diff-removed-italic; underline: $diff-removed-underline; reverse: $diff-removed-reverse }
ChangeList::row:selected,
ChangeList::line.added:selected,
ChangeList::line.removed:selected              { fg: $viewer-selected-text-fg; bg: $viewer-selected-text-bg; bold: $viewer-selected-text-bold; dim: $viewer-selected-text-dim; italic: $viewer-selected-text-italic; underline: $viewer-selected-text-underline; reverse: $viewer-selected-text-reverse }

/* The dBase viewer (File > View > As DataBase): TDBWindow takes CDBWindow,
   the dBase viewer group [166] to [171] -- its frame, icons, the field
   titles, the records and the cursor's cell.  TDBIndicator draws over the
   bottom frame in the frame's colour, passive while another window is
   active (GetColor(1 + Byte(sfActive))). */
DBWindow                                       { fg: $dbase-frame-passive-fg; bg: $dbase-frame-passive-bg; bold: $dbase-frame-passive-bold; dim: $dbase-frame-passive-dim; italic: $dbase-frame-passive-italic; underline: $dbase-frame-passive-underline; reverse: $dbase-frame-passive-reverse }
DBWindow:active                                { fg: $dbase-frame-active-fg; bg: $dbase-frame-active-bg; bold: $dbase-frame-active-bold; dim: $dbase-frame-active-dim; italic: $dbase-frame-active-italic; underline: $dbase-frame-active-underline; reverse: $dbase-frame-active-reverse }
DBWindow::title                                { fg: $dbase-frame-passive-fg; bg: $dbase-frame-passive-bg; bold: $dbase-frame-passive-bold; dim: $dbase-frame-passive-dim; italic: $dbase-frame-passive-italic; underline: $dbase-frame-passive-underline; reverse: $dbase-frame-passive-reverse }
DBWindow:active::title                         { fg: $dbase-frame-active-fg; bg: $dbase-frame-active-bg; bold: $dbase-frame-active-bold; dim: $dbase-frame-active-dim; italic: $dbase-frame-active-italic; underline: $dbase-frame-active-underline; reverse: $dbase-frame-active-reverse }
DBWindow::icon                                 { fg: $dbase-frame-icons-fg; bg: $dbase-frame-icons-bg; bold: $dbase-frame-icons-bold; dim: $dbase-frame-icons-dim; italic: $dbase-frame-icons-italic; underline: $dbase-frame-icons-underline; reverse: $dbase-frame-icons-reverse }
DBWindow StaticText#indicator                  { fg: $dbase-frame-passive-fg; bg: $dbase-frame-passive-bg; bold: $dbase-frame-passive-bold; dim: $dbase-frame-passive-dim; italic: $dbase-frame-passive-italic; underline: $dbase-frame-passive-underline; reverse: $dbase-frame-passive-reverse }
DBWindow:active StaticText#indicator           { fg: $dbase-frame-active-fg; bg: $dbase-frame-active-bg; bold: $dbase-frame-active-bold; dim: $dbase-frame-active-dim; italic: $dbase-frame-active-italic; underline: $dbase-frame-active-underline; reverse: $dbase-frame-active-reverse }
DBViewer                                       { fg: $dbase-normal-text-fg; bg: $dbase-normal-text-bg; bold: $dbase-normal-text-bold; dim: $dbase-normal-text-dim; italic: $dbase-normal-text-italic; underline: $dbase-normal-text-underline; reverse: $dbase-normal-text-reverse }
DBViewer::titles                               { fg: $dbase-fields-titles-fg; bg: $dbase-fields-titles-bg; bold: $dbase-fields-titles-bold; dim: $dbase-fields-titles-dim; italic: $dbase-fields-titles-italic; underline: $dbase-fields-titles-underline; reverse: $dbase-fields-titles-reverse }
DBViewer::cursor                               { fg: $dbase-cursor-fg; bg: $dbase-cursor-bg; bold: $dbase-cursor-bold; dim: $dbase-cursor-dim; italic: $dbase-cursor-italic; underline: $dbase-cursor-underline; reverse: $dbase-cursor-reverse }


/* The editor: TEditWindow takes CUniWindow, the Editor/Spreadsheet group
   [70] to [77] -- TEditFrame's frame, icons and title, TEditScrollBar's page
   and icons, the text and a block.  TInfoLine draws over the bottom frame in
   GetColor(8), the active frame's colour.  The caret is DN's BlockCursor
   while overwriting; while inserting it is an I-beam (a departure, asked
   for: DN's NormalCursor was an underline, which modern terminals draw thin
   and hard to find in text). */
EditWindow                                     { fg: $editor-frame-passive-fg; bg: $editor-frame-passive-bg; bold: $editor-frame-passive-bold; dim: $editor-frame-passive-dim; italic: $editor-frame-passive-italic; underline: $editor-frame-passive-underline; reverse: $editor-frame-passive-reverse }
EditWindow:active                              { fg: $editor-frame-active-fg;  bg: $editor-frame-active-bg; bold: $editor-frame-active-bold; dim: $editor-frame-active-dim; italic: $editor-frame-active-italic; underline: $editor-frame-active-underline; reverse: $editor-frame-active-reverse }
EditWindow::title                              { fg: $editor-frame-passive-fg; bg: $editor-frame-passive-bg; bold: $editor-frame-passive-bold; dim: $editor-frame-passive-dim; italic: $editor-frame-passive-italic; underline: $editor-frame-passive-underline; reverse: $editor-frame-passive-reverse }
EditWindow:active::title                       { fg: $editor-frame-title-fg;   bg: $editor-frame-title-bg; bold: $editor-frame-title-bold; dim: $editor-frame-title-dim; italic: $editor-frame-title-italic; underline: $editor-frame-title-underline; reverse: $editor-frame-title-reverse }
/* A changed text writes the title in `$modified-title', yellow in the DOS
   themes (a departure, asked for: DN marked it on the info line alone). */
EditWindow.modified::title                     { fg: $modified-title-fg }
EditWindow::icon                               { fg: $editor-frame-icons-fg;   bg: $editor-frame-icons-bg; bold: $editor-frame-icons-bold; dim: $editor-frame-icons-dim; italic: $editor-frame-icons-italic; underline: $editor-frame-icons-underline; reverse: $editor-frame-icons-reverse }
EditWindow StaticText#info                     { fg: $editor-frame-active-fg;  bg: $editor-frame-active-bg; bold: $editor-frame-active-bold; dim: $editor-frame-active-dim; italic: $editor-frame-active-italic; underline: $editor-frame-active-underline; reverse: $editor-frame-active-reverse }
/* A departure: (↕) under Vertical blocks, the info line's colours reversed --
   it stands out whatever the theme. */
EditWindow InfoLine::column_block              { reverse: true }
/* A departure: the line-number gutter (LineGutter) -- DN numbered no lines.
   Navigator's `$gutter' and `$gutter-current', aliases of the editor's
   passive and active frame [70]/[71] in the DOS themes. */
LineGutter                                     { fg: $gutter-fg;         bg: $gutter-bg;         bold: $gutter-bold;         dim: $gutter-dim;         italic: $gutter-italic;         underline: $gutter-underline;         reverse: $gutter-reverse }
LineGutter::current                            { fg: $gutter-current-fg; bg: $gutter-current-bg; bold: $gutter-current-bold; dim: $gutter-current-dim; italic: $gutter-current-italic; underline: $gutter-current-underline; reverse: $gutter-current-reverse }
/* A departure: a language server's mark on a line with a problem, in the
   gutter's blank -- an error in the error box's colours, a warning in a changed
   title's, anything less the gutter's own; the text is only underlined. */
LineGutter::error                              { fg: $error-dialog-fg;   bg: $error-dialog-bg;   bold: true }
LineGutter::warning                            { fg: $modified-title-fg; bg: $gutter-bg;         bold: true }
LineGutter::note                               { fg: $gutter-fg;         bg: $gutter-bg }
/* A departure: the option strip (OptionStrip) -- DN had none.  The active
   frame's colours, an option that is on reversed as (↕) is, one that cannot
   run now faint. */
EditWindow OptionStrip                         { fg: $editor-frame-active-fg;  bg: $editor-frame-active-bg; bold: $editor-frame-active-bold; dim: $editor-frame-active-dim; italic: $editor-frame-active-italic; underline: $editor-frame-active-underline; reverse: $editor-frame-active-reverse }
EditWindow OptionStrip::item:checked           { reverse: true }
EditWindow OptionStrip::item:disabled          { dim: true }
EditWindow ScrollBar                           { fg: $editor-scroll-bar-page-fg;  bg: $editor-scroll-bar-page-bg; bold: $editor-scroll-bar-page-bold; dim: $editor-scroll-bar-page-dim; italic: $editor-scroll-bar-page-italic; underline: $editor-scroll-bar-page-underline; reverse: $editor-scroll-bar-page-reverse }
EditWindow ScrollBar::arrow,
EditWindow ScrollBar::thumb                    { fg: $editor-scroll-bar-icons-fg; bg: $editor-scroll-bar-icons-bg; bold: $editor-scroll-bar-icons-bold; dim: $editor-scroll-bar-icons-dim; italic: $editor-scroll-bar-icons-italic; underline: $editor-scroll-bar-icons-underline; reverse: $editor-scroll-bar-icons-reverse }
/* A departure, asked for: a project's window (File > Projects) -- its tree
   in the directory tree's colours, without a frame of its own, and the tab
   strip over the text in the editor frame's, the tab shown as Settings' current
   tab is while it has the keyboard: a focused button's colours (a button's own
   background is the frame's in several themes, which would hide it). */
ProjectTree                                    { fg: $tree-normal-tree-fg; bg: $tree-normal-tree-bg; bold: $tree-normal-tree-bold; dim: $tree-normal-tree-dim; italic: $tree-normal-tree-italic; underline: $tree-normal-tree-underline; reverse: $tree-normal-tree-reverse }
ProjectTree::node                              { fg: $tree-normal-nodes-fg; bg: $tree-normal-nodes-bg; bold: $tree-normal-nodes-bold; dim: $tree-normal-nodes-dim; italic: $tree-normal-nodes-italic; underline: $tree-normal-nodes-underline; reverse: $tree-normal-nodes-reverse }
ProjectTree::node:selected                     { fg: $tree-selected-passive-fg; bg: $tree-selected-passive-bg; bold: $tree-selected-passive-bold; dim: $tree-selected-passive-dim; italic: $tree-selected-passive-italic; underline: $tree-selected-passive-underline; reverse: $tree-selected-passive-reverse }
ProjectTree:focused::node:selected             { fg: $tree-selected-node-fg; bg: $tree-selected-node-bg; bold: $tree-selected-node-bold; dim: $tree-selected-node-dim; italic: $tree-selected-node-italic; underline: $tree-selected-node-underline; reverse: $tree-selected-node-reverse }
TabStrip                                       { fg: $editor-frame-passive-fg; bg: $editor-frame-passive-bg; bold: $editor-frame-passive-bold; dim: $editor-frame-passive-dim; italic: $editor-frame-passive-italic; underline: $editor-frame-passive-underline; reverse: $editor-frame-passive-reverse }
TabStrip::tab                                  { fg: $editor-frame-passive-fg; bg: $editor-frame-passive-bg; bold: $editor-frame-passive-bold; dim: $editor-frame-passive-dim; italic: $editor-frame-passive-italic; underline: $editor-frame-passive-underline; reverse: $editor-frame-passive-reverse }
TabStrip::tab:selected                         { fg: $dialog-button-selected-fg; bg: $dialog-button-selected-bg; bold: $dialog-button-selected-bold; dim: $dialog-button-selected-dim; italic: $dialog-button-selected-italic; underline: $dialog-button-selected-underline; reverse: $dialog-button-selected-reverse }
TabStrip::close                                { fg: $editor-frame-icons-fg; bg: $editor-frame-icons-bg; bold: $editor-frame-icons-bold; dim: $editor-frame-icons-dim; italic: $editor-frame-icons-italic; underline: $editor-frame-icons-underline; reverse: $editor-frame-icons-reverse }
TabStrip::close:selected                       { fg: $dialog-button-selected-fg; bg: $dialog-button-selected-bg; bold: $dialog-button-selected-bold; dim: $dialog-button-selected-dim; italic: $dialog-button-selected-italic; underline: $dialog-button-selected-underline; reverse: $dialog-button-selected-reverse }
TabStrip::mark                                 { fg: $editor-frame-passive-fg; bg: $editor-frame-passive-bg; bold: $editor-frame-passive-bold; dim: $editor-frame-passive-dim; italic: $editor-frame-passive-italic; underline: $editor-frame-passive-underline; reverse: $editor-frame-passive-reverse }
TabStrip::mark:selected                        { fg: $dialog-button-selected-fg; bg: $dialog-button-selected-bg; bold: $dialog-button-selected-bold; dim: $dialog-button-selected-dim; italic: $dialog-button-selected-italic; underline: $dialog-button-selected-underline; reverse: $dialog-button-selected-reverse }
TabStrip::mark, TabStrip::mark:selected        { fg: $modified-title-fg }
TabStrip::arrow                                { fg: $editor-frame-icons-fg; bg: $editor-frame-icons-bg; bold: $editor-frame-icons-bold; dim: $editor-frame-icons-dim; italic: $editor-frame-icons-italic; underline: $editor-frame-icons-underline; reverse: $editor-frame-icons-reverse }

FileEditor                                     { fg: $editor-normal-text-fg;   bg: $editor-normal-text-bg; caret: bar; bold: $editor-normal-text-bold; dim: $editor-normal-text-dim; italic: $editor-normal-text-italic; underline: $editor-normal-text-underline; reverse: $editor-normal-text-reverse }
FileEditor:overwrite                           { caret: block }
FileEditor::selected                           { fg: $editor-selected-text-fg; bg: $editor-selected-text-bg; bold: $editor-selected-text-bold; dim: $editor-selected-text-dim; italic: $editor-selected-text-italic; underline: $editor-selected-text-underline; reverse: $editor-selected-text-reverse }
/* The Find bar (Ctrl+F, a departure): a small box of a dialog's colours over
   the edit area's corner, so its lines and history buttons are a dialog's;
   a switch that is on reversed, as the option strip's; "Bad pattern" and
   "No matches" in the error box's colours. */
EditWindow FindBar                             { fg: $dialog-frame-background-fg; bg: $dialog-frame-background-bg; border: single; bold: $dialog-frame-background-bold; dim: $dialog-frame-background-dim; italic: $dialog-frame-background-italic; underline: $dialog-frame-background-underline; reverse: $dialog-frame-background-reverse }
EditWindow FindBar::switch:checked             { reverse: true }
EditWindow FindBar::arrow                      { bold: true }
EditWindow FindBar::button                     { underline: true }
EditWindow FindBar::error                      { fg: $error-dialog-fg; bg: $error-dialog-bg }
/* The Find bar's other matches (a departure, with the bar): the line's own
   colours reversed and underlined -- readable in every theme, and no theme
   needs a slot of its own; the match found is `::selected'. */
FileEditor::match                              { fg: $editor-normal-text-fg; bg: $editor-normal-text-bg; reverse: true; underline: true }
FileEditor::match:current_line                 { fg: $editor-highlight-current-line-fg; bg: $editor-highlight-current-line-bg; reverse: true; underline: true }
/* HiliteLine and HiliteColumn: the Editor group's [182], [183] and [185]. */
FileEditor::current_line                       { fg: $editor-highlight-current-line-fg;          bg: $editor-highlight-current-line-bg; bold: $editor-highlight-current-line-bold; dim: $editor-highlight-current-line-dim; italic: $editor-highlight-current-line-italic; underline: $editor-highlight-current-line-underline; reverse: $editor-highlight-current-line-reverse }
FileEditor::current_line_selected              { fg: $editor-highlight-current-line-selected-fg; bg: $editor-highlight-current-line-selected-bg; bold: $editor-highlight-current-line-selected-bold; dim: $editor-highlight-current-line-selected-dim; italic: $editor-highlight-current-line-selected-italic; underline: $editor-highlight-current-line-selected-underline; reverse: $editor-highlight-current-line-selected-reverse }
FileEditor::current_column                     { fg: $editor-highlight-current-column-fg;        bg: $editor-highlight-current-column-bg; bold: $editor-highlight-current-column-bold; dim: $editor-highlight-current-column-dim; italic: $editor-highlight-current-column-italic; underline: $editor-highlight-current-column-underline; reverse: $editor-highlight-current-column-reverse }
/* DN's column ruler while the right button drags (``RulerVisible``):
   ``GetColor($4240)``, the editor menu's Normal [64] and Shortcut [66]. */
FileEditor::ruler                              { fg: $editor-menu-normal-fg;   bg: $editor-menu-normal-bg;   bold: $editor-menu-normal-bold;   dim: $editor-menu-normal-dim;   italic: $editor-menu-normal-italic;   underline: $editor-menu-normal-underline;   reverse: $editor-menu-normal-reverse }
FileEditor::ruler_tens                         { fg: $editor-menu-shortcut-fg; bg: $editor-menu-shortcut-bg; bold: $editor-menu-shortcut-bold; dim: $editor-menu-shortcut-dim; italic: $editor-menu-shortcut-italic; underline: $editor-menu-shortcut-underline; reverse: $editor-menu-shortcut-reverse }
/* Syntax highlight: a token's classes are its Pygments type's pieces
   (navigator/lib/highlight/), so `::token.string' takes every string and
   `::token.literal.string.doc' docstrings alone.  DN's four: comments in
   their own colour [164] ([184] on the current line); symbols [189],
   strings [190] and numbers [191] only their foreground, over the normal or
   current line's background, as `Draw' laid `CC[n] and 15' on `C and $F0'.
   Keywords are `$keyword', normal text but in the default theme (DN left
   them plain), `and'/`not'/`in' among them; names stay plain.
   The `:current_line' rule comes first so the classes' foregrounds win. */
FileEditor::token:current_line                 { fg: $editor-highlight-current-line-fg;          bg: $editor-highlight-current-line-bg; bold: $editor-highlight-current-line-bold; dim: $editor-highlight-current-line-dim; italic: $editor-highlight-current-line-italic; underline: $editor-highlight-current-line-underline; reverse: $editor-highlight-current-line-reverse }
FileEditor::token.comment                      { fg: $editor-highlight-comments-fg;              bg: $editor-highlight-comments-bg; bold: $editor-highlight-comments-bold; dim: $editor-highlight-comments-dim; italic: $editor-highlight-comments-italic; underline: $editor-highlight-comments-underline; reverse: $editor-highlight-comments-reverse }
FileEditor::token.comment:current_line         { fg: $editor-highlight-cur-line-comments-fg;     bg: $editor-highlight-cur-line-comments-bg; bold: $editor-highlight-cur-line-comments-bold; dim: $editor-highlight-cur-line-comments-dim; italic: $editor-highlight-cur-line-comments-italic; underline: $editor-highlight-cur-line-comments-underline; reverse: $editor-highlight-cur-line-comments-reverse }
FileEditor::token.operator,
FileEditor::token.punctuation                  { fg: $editor-highlight-symbols-fg }
FileEditor::token.string                       { fg: $editor-highlight-strings-fg }
FileEditor::token.number                       { fg: $editor-highlight-numbers-fg }
FileEditor::token.keyword,
FileEditor::token.operator.word                { fg: $keyword-fg; bold: $keyword-bold; dim: $keyword-dim; italic: $keyword-italic; underline: $keyword-underline; reverse: $keyword-reverse }
/* A heading -- Markdown's `#', reStructuredText's, a diff's file and hunk
   lines -- bold in `$heading', the keywords' colour in every DOS theme, as
   the viewer's Markdown view draws one in `$viewer-heading' (a departure:
   DN's editor knew no headings). */
FileEditor::token.generic.heading,
FileEditor::token.generic.subheading           { fg: $heading-fg; bold: true }
/* The viewer had no highlighting in DN.  It takes its own entries --
   `$viewer-comments', `-symbols', `-strings', `-numbers', `-keyword' --
   aliases of the editor's slots, so a palette colours both alike unless its
   viewer's ground differs from its editor's (dosshell's black viewer on a
   white editor), where a theme departs.  The quick view keeps the editor's:
   its ground is the editor's in every palette. */
PreviewView::token.comment,
FileViewer::token.comment                      { fg: $viewer-comments-fg }
PreviewView::token.operator,
FileViewer::token.operator,
PreviewView::token.punctuation,
FileViewer::token.punctuation                  { fg: $viewer-symbols-fg }
PreviewView::token.string,
FileViewer::token.string                       { fg: $viewer-strings-fg }
PreviewView::token.number,
FileViewer::token.number                       { fg: $viewer-numbers-fg }
PreviewView::token.keyword,
FileViewer::token.keyword,
PreviewView::token.operator.word,
FileViewer::token.operator.word                { fg: $viewer-keyword-fg }
PreviewView::token.generic.heading,
FileViewer::token.generic.heading,
PreviewView::token.generic.subheading,
FileViewer::token.generic.subheading           { fg: $viewer-heading-fg; bold: true }
QuickViewer FileViewer::token.comment          { fg: $editor-highlight-comments-fg }
QuickViewer FileViewer::token.operator,
QuickViewer FileViewer::token.punctuation      { fg: $editor-highlight-symbols-fg }
QuickViewer FileViewer::token.string           { fg: $editor-highlight-strings-fg }
QuickViewer FileViewer::token.number           { fg: $editor-highlight-numbers-fg }
QuickViewer FileViewer::token.keyword,
QuickViewer FileViewer::token.operator.word    { fg: $keyword-fg }
QuickViewer FileViewer::token.generic.heading,
QuickViewer FileViewer::token.generic.subheading { fg: $heading-fg; bold: true }
/* A departure too, DN's viewer had no Markdown reading (View > Markdown):
   headings in `$viewer-heading', emphasis by attribute, code in the
   strings' colour (a block's in the text's, its tokens the highlight's), the
   furniture -- rules, tables, quote gutters -- in the comments', links and
   bullets in `$viewer-links' (the frame icons' colour).  The theme's own
   variables only, so every theme has them. */
FileViewer::md.heading                         { fg: $viewer-heading-fg; bold: true }
FileViewer::md.strong                          { fg: $viewer-symbols-fg; bold: true }
FileViewer::md.emph                            { italic: true }
FileViewer::md.strike                          { dim: true }
FileViewer::md.code                            { fg: $viewer-strings-fg }
FileViewer::md.code.block                      { fg: $viewer-normal-text-fg }
FileViewer::md.link                            { fg: $viewer-links-fg; underline: true }
FileViewer::md.image                           { fg: $viewer-numbers-fg }
FileViewer::md.bullet                          { fg: $viewer-links-fg }
FileViewer::md.quote                           { fg: $viewer-comments-fg; italic: true }
FileViewer::md.rule,
FileViewer::md.table,
FileViewer::md.html                            { fg: $viewer-comments-fg }
FileViewer::md.th                              { bold: true }

/* A departure, asked for: the editor's split preview of Markdown and HTML
   (PreviewView) -- exactly F3's Markup view: the viewer's ground, its rendered
   parts' and its code tokens' colours (the editor's ground made some of them
   unreadable: dosshell's white headings on white). */
PreviewView                                    { fg: $viewer-normal-text-fg; bg: $viewer-normal-text-bg; bold: $viewer-normal-text-bold; dim: $viewer-normal-text-dim; italic: $viewer-normal-text-italic; underline: $viewer-normal-text-underline; reverse: $viewer-normal-text-reverse }
PreviewView::md.heading                        { fg: $viewer-heading-fg; bold: true }
PreviewView::md.strong                         { fg: $viewer-symbols-fg; bold: true }
PreviewView::md.emph                           { italic: true }
PreviewView::md.strike                         { dim: true }
PreviewView::md.code                           { fg: $viewer-strings-fg }
PreviewView::md.code.block                     { fg: $viewer-normal-text-fg }
PreviewView::md.link                           { fg: $viewer-links-fg; underline: true }
PreviewView::md.image                          { fg: $viewer-numbers-fg }
PreviewView::md.bullet                         { fg: $viewer-links-fg }
PreviewView::md.quote                          { fg: $viewer-comments-fg; italic: true }
PreviewView::md.rule,
PreviewView::md.table,
PreviewView::md.html                           { fg: $viewer-comments-fg }
PreviewView::md.th                             { bold: true }

/* The error box's traceback (ErrorDialog, TraceList) is code, so it is shown
   as the editor shows code: the editor's text and current line, and its
   highlight colours, which a dialog list's own cyan would swallow.  Pygments'
   `pytb' adds the frame's file name (`name.builtin', a string), the header
   (`generic.traceback', as a comment) and the exception (`generic.error', as
   a keyword).  `:selected' first, so the classes' foregrounds win. */
ErrorDialog TraceList                          { fg: $editor-normal-text-fg; bg: $editor-normal-text-bg; bold: $editor-normal-text-bold; dim: $editor-normal-text-dim; italic: $editor-normal-text-italic; underline: $editor-normal-text-underline; reverse: $editor-normal-text-reverse }
ErrorDialog TraceList::row:selected,
ErrorDialog TraceList::token:selected          { fg: $editor-highlight-current-line-fg; bg: $editor-highlight-current-line-bg; bold: $editor-highlight-current-line-bold; dim: $editor-highlight-current-line-dim; italic: $editor-highlight-current-line-italic; underline: $editor-highlight-current-line-underline; reverse: $editor-highlight-current-line-reverse }
ErrorDialog TraceList::token.comment,
ErrorDialog TraceList::token.generic.traceback { fg: $editor-highlight-comments-fg }
ErrorDialog TraceList::token.operator,
ErrorDialog TraceList::token.punctuation       { fg: $editor-highlight-symbols-fg }
ErrorDialog TraceList::token.string,
ErrorDialog TraceList::token.name.builtin      { fg: $editor-highlight-strings-fg }
ErrorDialog TraceList::token.number            { fg: $editor-highlight-numbers-fg }
ErrorDialog TraceList::token.keyword,
ErrorDialog TraceList::token.operator.word,
ErrorDialog TraceList::token.generic.error     { fg: $keyword-fg; bold: $keyword-bold; dim: $keyword-dim; italic: $keyword-italic; underline: $keyword-underline; reverse: $keyword-reverse }

/* A tree in a dialog: the Dialogs group's Tree, [104] to [110].  The path
   line under it (TDTreeInfoView in Choose Directory) is the Information
   pane, [61]. */
Modal StaticText#info                 { fg: $dialog-information-pane-fg;  bg: $dialog-information-pane-bg; bold: $dialog-information-pane-bold; dim: $dialog-information-pane-dim; italic: $dialog-information-pane-italic; underline: $dialog-information-pane-underline; reverse: $dialog-information-pane-reverse }
/* TFileInfoPane, CInfoPane: the file dialog's path and focused entry, the
   same Information pane, [61]. */
FileInfoPane                          { fg: $dialog-information-pane-fg;  bg: $dialog-information-pane-bg; bold: $dialog-information-pane-bold; dim: $dialog-information-pane-dim; italic: $dialog-information-pane-italic; underline: $dialog-information-pane-underline; reverse: $dialog-information-pane-reverse }
/* TTable in *ASCII Chart*: the dialog's text, and TTable.BlockCursor's caret. */
CharTable                             { fg: $dialog-static-text-fg;       bg: $dialog-static-text-bg; caret: block; bold: $dialog-static-text-bold; dim: $dialog-static-text-dim; italic: $dialog-static-text-italic; underline: $dialog-static-text-underline; reverse: $dialog-static-text-reverse }
/* The Character Table's grid, a dialog's list: its cursor cell stays shown
   with the keyboard elsewhere, as List selected [59], and List focused [58]
   while the grid has it. */
Modal UnicodeGrid::row:selected       { fg: $dialog-list-selected-fg;     bg: $dialog-list-selected-bg; bold: $dialog-list-selected-bold; dim: $dialog-list-selected-dim; italic: $dialog-list-selected-italic; underline: $dialog-list-selected-underline; reverse: $dialog-list-selected-reverse }
Modal UnicodeGrid:focused::row:selected { fg: $dialog-list-focused-fg;    bg: $dialog-list-focused-bg; bold: $dialog-list-focused-bold; dim: $dialog-list-focused-dim; italic: $dialog-list-focused-italic; underline: $dialog-list-focused-underline; reverse: $dialog-list-focused-reverse }
Modal TreeView                        { fg: $dialog-tree-normal-tree-fg;      bg: $dialog-tree-normal-tree-bg; bold: $dialog-tree-normal-tree-bold; dim: $dialog-tree-normal-tree-dim; italic: $dialog-tree-normal-tree-italic; underline: $dialog-tree-normal-tree-underline; reverse: $dialog-tree-normal-tree-reverse }
Modal TreeView::node                  { fg: $dialog-tree-normal-nodes-fg;     bg: $dialog-tree-normal-nodes-bg; bold: $dialog-tree-normal-nodes-bold; dim: $dialog-tree-normal-nodes-dim; italic: $dialog-tree-normal-nodes-italic; underline: $dialog-tree-normal-nodes-underline; reverse: $dialog-tree-normal-nodes-reverse }
Modal TreeView::node:selected         { fg: $dialog-tree-selected-passive-fg; bg: $dialog-tree-selected-passive-bg; bold: $dialog-tree-selected-passive-bold; dim: $dialog-tree-selected-passive-dim; italic: $dialog-tree-selected-passive-italic; underline: $dialog-tree-selected-passive-underline; reverse: $dialog-tree-selected-passive-reverse }
Modal TreeView:focused::node:selected { fg: $dialog-tree-selected-node-fg;    bg: $dialog-tree-selected-node-bg; bold: $dialog-tree-selected-node-bold; dim: $dialog-tree-selected-node-dim; italic: $dialog-tree-selected-node-italic; underline: $dialog-tree-selected-node-underline; reverse: $dialog-tree-selected-node-reverse }

/* Running as root: `Shell' carries `.root', and every window and dialog title
   under it goes white on dark red, so a root session cannot be mistaken for
   another.  DOS had no root and DN no slot for it, so `$root-title' is one of
   palconv's DERIVED variables carrying a colour of its own.
   Last in the sheet on purpose: `.root Window::title' ties `FileWindow:active
   ::title' and its kin on specificity, and source order breaks the tie.  The
   active panel's title goes the same way, and so does Quick View's while it
   holds the keyboard; a passive one keeps the theme's. */
.root Window::title,
.root Modal::title,
.root Panel:focused::title,
.root QuickViewer:focus_within::title          { fg: $root-title-fg; bg: $root-title-bg; bold: $root-title-bold; dim: $root-title-dim; italic: $root-title-italic; underline: $root-title-underline; reverse: $root-title-reverse }
