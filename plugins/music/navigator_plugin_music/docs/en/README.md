# Music

The music plugin reads the tags of your songs -- MP3, FLAC, Ogg, Opus, M4A and others -- shows them in the panels,
renames songs by them, and edits them.

## In the panels

The *Columns Setup* box (`Alt+K`) has, for the detailed view, *Artist*, *Album*, *Title*, *Track* (`3/12`) and *Length*
(`3:45`), all off at first. `Alt+B` (sort order) has *by album and track*: by album artist, album, disc and track, the
way an album plays.

The songs are read only while one of these columns is shown, or the panel is sorted by album, so a directory where
you do not use them costs nothing.

## Rename by tags

Select songs and choose `Utilities > Plugins > Music tags > Rename by tags...` (also in `File > Rename tools`). It opens the
multi-rename box (`Alt+A`) with each song's tags as fields of the name mask, beginning with `[F:track] - [F:title]`:
`track01.mp3` becomes `01 - Hells Bells.mp3`. Change the mask as you like:

| Field | What it puts in |
|---|---|
| `[F:artist]`, `[F:albumartist]` | The artist, the album's artist |
| `[F:album]`, `[F:title]`, `[F:genre]` | The album, the song's title, its genre |
| `[F:track]`, `[F:disc]` | The track number, two digits wide (`03`); the disc number |
| `[F:year]` | The year |

A `/` in a tag (`AC/DC`) becomes `_`, and a song without a tag leaves that field empty. Everything the box does is
there: the preview of every new name, the checks, and `Ctrl+Z`.

## Edit tags

`Utilities > Plugins > Music tags > Edit tags...`, or *Music: edit tags...* in a song's right-click menu (under *Plugins*), shows the title, artist,
album, album artist, year, track, disc and genre. With several songs selected, a field shows what they all have, and is
empty where they differ: only the fields you change are written, to every selected song. Emptying a field they all had
removes that tag.

The songs are written on a thread, with a progress box for many. `File > Undo` (`Ctrl+Z`) puts the old tags back.

The plugin needs the `mutagen` Python package; without it the commands are greyed and say so.
