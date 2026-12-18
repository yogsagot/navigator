# Packages

The packages plugin tells you which installed package a file came from, and lets you browse what each package
installed. It reads the system's own package database: dpkg's on Debian and Ubuntu, pacman's on Arch, rpm's on Fedora
and openSUSE.

## The Package column

The *Columns Setup* box (`Alt+K`) has a *Package* column for the detailed view, off at first: the package that installed
each file. Files no package installed, and directories several packages share, show nothing. `Alt+B` (sort order) has
*by package*.

The first time the column is shown, the package database is read in the background, which takes a few seconds on a
system with many packages; the column fills in when it is done. It is read again only after packages are installed or
removed.

## Package of this file

*Package of this file* in a file's right-click menu (under *Plugins*) says which package installed it, with its version, and offers to
list all of that package's files as a find listing, to view or copy them; `..` returns to the directory.

On a system where `/bin` is a link to `/usr/bin`, a file is found whichever of the two paths its package listed.

## Installed packages

`Utilities > Link > Installed packages...`, or the address `pkg:///`, opens a panel of every installed package, with its
installed size. Inside a package are the files it installed, in their directories, as they are on the disk now: `F3`
views one and `F5` copies it out. Nothing can be changed there.

In that panel, *Go to file on disk* in the right-click menu (under *Plugins*) takes the panel to the file where it really is.
