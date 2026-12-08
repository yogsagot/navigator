/* The fifteen puzzle: a dialog's frame and text, the tiles as buttons -- one already in its place as the
   default button is. */
FifteenWindow,
FifteenWindow:active              { fg: $dialog-frame-background-fg; bg: $dialog-frame-background-bg; bold: $dialog-frame-background-bold; dim: $dialog-frame-background-dim; italic: $dialog-frame-background-italic; underline: $dialog-frame-background-underline; reverse: $dialog-frame-background-reverse }
FifteenWindow StaticText          { fg: $dialog-static-text-fg; bg: $dialog-static-text-bg; bold: $dialog-static-text-bold; dim: $dialog-static-text-dim; italic: $dialog-static-text-italic; underline: $dialog-static-text-underline; reverse: $dialog-static-text-reverse }
TileBoard                         { fg: $dialog-static-text-fg; bg: $dialog-static-text-bg; bold: $dialog-static-text-bold; dim: $dialog-static-text-dim; italic: $dialog-static-text-italic; underline: $dialog-static-text-underline; reverse: $dialog-static-text-reverse }
TileBoard::tile                   { fg: $dialog-button-normal-fg; bg: $dialog-button-normal-bg; bold: $dialog-button-normal-bold; dim: $dialog-button-normal-dim; italic: $dialog-button-normal-italic; underline: $dialog-button-normal-underline; reverse: $dialog-button-normal-reverse }
TileBoard::home                   { fg: $dialog-button-default-fg; bg: $dialog-button-default-bg; bold: $dialog-button-default-bold; dim: $dialog-button-default-dim; italic: $dialog-button-default-italic; underline: $dialog-button-default-underline; reverse: $dialog-button-default-reverse }
