# PDF tools

The PDF tools work on the PDF files selected in the panel: tagged ones, or the one under the cursor. They are under
`Utilities > Plugins > PDF tools`; *Rotate pages* and *Extract pages* are also in a PDF's right-click menu (under *Plugins*).

Every new file goes beside the original, in the same directory, and an existing file is never overwritten: a name that
is taken gets a number, as in `merged (2).pdf`. The only exception is *Rotate pages* with *Replace the original*.
A file is written whole or not at all, and a long operation shows its progress and can be stopped.

## Merge

`Merge...` puts the pages of the selected PDFs (two or more) one after another in a new file. The box lists them in
the order their pages will follow: move one with *Move up* and *Move down*, and give the new file a name (`merged.pdf`
at first).

## Split into pages

Every page of each selected PDF becomes a file of its own: `report.pdf` gives `report-001.pdf`, `report-002.pdf` and
so on.

## Extract pages

Asks which pages, then writes them, in the order written, into a new file named after them: `report-p1-3,5.pdf`.
Pages are written as in a print dialog: `1-3, 5, 8-` is pages 1 to 3, page 5, and page 8 to the end; `3,1` puts page 3
before page 1.

## Rotate pages

Asks which pages (all at first) and which way: 90 degrees clockwise, 180 degrees, or 90 degrees anticlockwise. The
result goes into `report-rotated.pdf`, or, with *Replace the original*, over the file itself.

## Encrypt and decrypt

`Encrypt...` asks for a password twice and writes `report-encrypted.pdf`, which asks for that password when it is
opened. It uses AES-256 when the `cryptography` Python package is installed; without it, the weaker RC4 is used and you
are told so.

`Decrypt...` asks for the password of the selected encrypted PDFs and writes `report-decrypted.pdf` without one.

A PDF that needs a password cannot be merged, split, extracted from or rotated: decrypt it first.
