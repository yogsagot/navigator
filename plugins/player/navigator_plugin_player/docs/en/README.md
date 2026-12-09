# Player

The player plugin plays music in the background while you work: select songs or whole directories in a panel and
play them, and a small window shows the queue. It uses [mpv](https://mpv.io), which must be installed (package
`mpv`); without it the commands are greyed and say so.

## Playing

`Utilities > Plugins > Play queue`, or the right-click menu (under *Plugins*) of a sound file or a directory:

| Command | What it does |
|---|---|
| *Play selected* | Plays the selected files (or the one under the cursor) now, in place of what was queued |
| *Add to queue* | Adds them after what is queued; plays them if nothing is playing |
| *Show player* | Opens the queue's window |
| *Stop* | Stops playing and empties the queue |

A directory is played whole, with everything in it. Playlists (`.m3u`, `.pls`, `.cue`) are played as the list they
are.

## The player

The window shows what plays, how far along it is, the volume, and the queue (`▶` marks the track playing). Closing
it leaves the music playing; *Show player* opens it again. Its keys:

| Key | What it does |
|---|---|
| `Space` | Pause, or play again |
| `Enter` | Play the track under the cursor |
| `Ctrl+Right` / `Ctrl+Left` | Next / previous track |
| `Right` / `Left` | Seek forward / back (5 seconds) |
| `Gray +` / `Gray -` | Volume up / down |
| `Ins` | Add the panel's selection to the queue |
| `Del` | Remove the track under the cursor from the queue |

The same are in the window's *Player* menu, and can be rebound in `Options > Configuration > Key bindings`.

## When Navigator quits

The music stops. With `stop_on_exit` off it plays on, and the next Navigator takes up the same queue.

## Settings

In `navigator.ini`, under `[plugin_player]`:

| Setting | What it does |
|---|---|
| `enter_plays` | `Enter` on a sound file plays it, in place of what `extensions.ini` says (off at first) |
| `stop_on_exit` | The music stops when Navigator quits (on at first) |
| `mpv_options` | What mpv is started with (`--no-video` at first: sound only) |
| `seek_seconds` | How far `Left` and `Right` seek (5) |
