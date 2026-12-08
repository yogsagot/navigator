# HTTP directories

The HTTP directories plugin opens a web server's directory listing in a panel: the pages Apache, nginx, lighttpd,
Caddy or `python -m http.server` make of a directory, such as a distribution's mirror, a build server's downloads or
a colleague's shared folder. Their files are listed as a directory's are. `F3` views one, `F5` copies files out to the
other panel, and `Enter` goes into a directory.

## Opening one

- `Utilities > Link > HTTP directory...`, or *HTTP directory...* under *Link* in the `Alt+F1`/`Alt+F2` box: type the
  address, such as `https://mirror.example.org/pub/`.
- On the command line at the start: `nav https://mirror.example.org/pub/`.

`Alt+H` (Disconnect) closes it, as it does any link.

## What is shown

The names come from the page's links: every link to something in that directory is an entry, and one ending in `/` is
a directory. Links elsewhere, the page's sorting links and its parent directory are left out. The time and size are
what the page shows. Many servers round the size (`12K`), so the panel's sizes can be approximate; the size used when
viewing or copying is the server's exact one.

`F3` reads a large file a piece at a time when the server allows it, so a big file opens at once. Otherwise the file is
fetched whole first. Nothing can be written: copying into the panel, deleting, renaming and making directories are
greyed out.

## Passwords

A server that asks for a password needs a login in the address: `https://ann@files.example.org/private/`. Navigator
then asks for the password, and *Save in keyring* keeps it in the desktop's keyring. It is sent to that server only,
and not passed on to wherever the server redirects.

Prefer `https://` addresses for anything that needs a password: over `http://` the password travels unencrypted.
