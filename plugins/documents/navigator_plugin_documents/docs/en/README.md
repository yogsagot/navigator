# Documents

The documents plugin lets F3 read books, office documents, notebooks, reStructuredText and PDF. They open in the viewer's *Markup view*, laid
out the way an HTML page is: headings, paragraphs, lists, tables drawn in box characters, and links you can follow.
`Shift+F3`, or `View > Markup view`, turns back to the file's own bytes.

| Files | What is shown |
|---|---|
| `.epub` | An EPUB book: its title, then every chapter in reading order |
| `.docx`, `.docm`, `.dotx`, `.dotm` | A Word document: headings, numbered and bulleted lists, tables, bold and italic, links, then the footnotes and endnotes |
| `.odt`, `.ott` | An OpenDocument text: headings, lists, tables, links, then the notes |
| `.ods`, `.ots` | An OpenDocument spreadsheet: each sheet a heading and a table of what its cells show, at most 2000 rows and 256 columns |
| `.odp`, `.otp` | An OpenDocument presentation: each slide a heading and its text |
| `.fb2`, `.fb2.zip` | A FictionBook book: title, authors, annotation, then its chapters, poems and epigraphs |
| `.ipynb` | A Jupyter notebook: its Markdown cells, each code cell coloured in the kernel's language, and what the cell printed |
| `.rst`, `.rest` | A reStructuredText page: sections, lists, tables, literal blocks and links, read by docutils |
| `.pdf` | A PDF's text, page by page, read by pypdf. Pictures are left out, and `F7` does not find a PDF's text, which is packed inside the file |

What a word processor lays out -- fonts, page breaks, pictures, columns -- is not shown; a picture is its description
in brackets, where it has one. A file of up to 64 MiB opens; only its text is read.

A file that is not what its name says, or is damaged, opens as a page saying why. So does a document that is
encrypted, or one whose parts would unpack to far more than the file holds.

## Settings

*Options > Settings > Documents* says whether F3 renders reStructuredText and PDF, and which file names each takes,
as masks separated by `;`. A format switched off opens as the file's own text. The changes hold from the next file
F3 opens.
