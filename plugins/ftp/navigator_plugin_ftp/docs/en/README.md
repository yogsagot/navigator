# FTP

The FTP plugin opens an FTP or FTPS server's files in a panel: browse them, view and edit files, and copy them in
and out with `F5`. It needs nothing installed: FTP is part of Python.

## Opening a server

`Utilities > Link > FTP...` (or *FTP* under *Link* in the `Alt+F1`/`Alt+F2` box) opens a link manager like the other
protocols' (Help's *Connections* page), with one more line:

- *Encrypt with TLS (FTPS)*: ticked, the session and the data go over TLS (`ftps://`); unticked, plain FTP
  (`ftp://`). A new link starts unticked.

A *Login* left empty logs in as anonymous. A password is asked for when the server wants one, and can be kept in the
desktop's keyring.

From the command line: `nav ftp://user@host/dir`, or `nav ftps://host/`.

## What works

Listing, viewing, editing, copying in and out, making directories, renaming, deleting and changing permissions work
as on the disk. A server that lists its files with `MLSD` gives their exact times; an older one's `LIST` is read as
well as it can be. A connection the server drops is made again.
