# SMB (Windows shares)

The SMB plugin opens a Windows or Samba share's files in a panel: browse them, view and edit files, and copy them in
and out with `F5`. It needs the `smbprotocol` Python package, which installing the plugin brings.

## Opening a share

`Utilities > Link > SMB (Windows share)...` (or *SMB* under *Link* in the `Alt+F1`/`Alt+F2` box) opens a link manager
like the other protocols' (Help's *Connections* page). The *Share/dir* line's first name is the share, and what
follows it a directory inside: `public/docs`. Left empty, the panel lists the server's shares.

A password is asked for when the server wants one, and can be kept in the desktop's keyring. With no *Login*,
Navigator connects as a guest, or with a Kerberos ticket you already have.

From the command line: `nav smb://user@server/share/dir`.

## What works

Listing, viewing, editing, copying in and out, making directories, renaming and deleting work as on the disk.
Windows permissions are not shown or changed.
