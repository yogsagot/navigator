"""The player's commands: from the panels (run from outside any widget), and the window's own."""

from __future__ import annotations

from navkit.commands import Command


class PlaySelected(Command):
    """*Play selected*: the selected files played now, in place of the queue."""

    title = "Play selected"


class AddToQueue(Command):
    """*Add to queue*: the selected files after what is queued."""

    title = "Add to play queue"


class ShowPlayer(Command):
    """*Show player*: the queue's window."""

    title = "Show player"


class StopPlayback(Command):
    """*Stop*: playback stopped and the queue emptied."""

    title = "Stop playback"


class PlayerPause(Command):
    title = "Pause or play"


class PlayerNext(Command):
    title = "Next track"


class PlayerPrevious(Command):
    title = "Previous track"


class PlayerForward(Command):
    title = "Seek forward"


class PlayerBack(Command):
    title = "Seek back"


class PlayerLouder(Command):
    title = "Volume up"


class PlayerQuieter(Command):
    title = "Volume down"


class PlayerRemove(Command):
    title = "Remove from queue"


class PlayerAdd(Command):
    title = "Add the panel's selection"
