/* The share window: a dialog's frame, and its QR code in fixed colours -- light modules drawn white on
   black -- since a phone reads a QR code only dark on light, whatever the theme. */
ShareWindow,
ShareWindow:active                    { fg: $dialog-frame-background-fg; bg: $dialog-frame-background-bg; bold: $dialog-frame-background-bold; dim: $dialog-frame-background-dim; italic: $dialog-frame-background-italic; underline: $dialog-frame-background-underline; reverse: $dialog-frame-background-reverse }
ShareWindow StaticText#qr             { fg: white; bg: black; bold: false; dim: false; italic: false; underline: false; reverse: false }
