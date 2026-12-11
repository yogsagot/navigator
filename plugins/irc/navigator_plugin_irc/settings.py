"""``[plugin_irc]`` in ``navigator.ini``: who the user is by default, and how the IRC client shows and keeps."""

from __future__ import annotations

import getpass
from pathlib import Path
from typing import ClassVar, cast

from navigator.settings import SETTINGS, Section, Setting


def _login() -> str:
    try:
        return getpass.getuser()
    except Exception:  # no name for the uid: a container's
        return "navigator"


class IrcData(Section):
    """The IRC client's settings.  Not DN's: a departure, asked for."""

    name = "plugin_irc"
    title = "IRC client"

    #: The switches its Settings page shows as one cluster of boxes.
    OPTIONS: ClassVar[tuple[str, ...]] = ("colours", "bell", "notify", "log", "auto_connect")

    nick: str = Setting(_login(), doc="The nick a network without its own is joined as")
    realname: str = Setting("Navigator user", doc="The real name WHOIS shows")
    quit_message: str = Setting("Navigator", doc="What is said when leaving a network")
    timestamp: str = Setting("%H:%M", doc="How each line's time is shown (strftime); empty for none")
    scrollback: int = Setting(2000, doc="How many lines each tab keeps on screen")
    highlights: str = Setting("", doc="Words besides the nick that highlight a line, comma-separated")
    colours: bool = Setting(True, doc="mIRC's colours and bold are shown; off, the text is plain")
    bell: bool = Setting(True, doc="A highlight or a private message rings the terminal's bell")
    notify: bool = Setting(True, doc="A highlight or a private message is a desktop notification "
                                     "while the terminal is not in front")
    log: bool = Setting(True, doc="Each tab's lines are written to a log in the plugin's data directory")
    auto_connect: bool = Setting(True, doc="Networks marked to connect at start do when Navigator starts")
    download_dir: str = Setting("", doc="Where files received by DCC go; empty: the desktop's download "
                                        "directory, else downloads in the plugin's data directory")
    dcc_ports: str = Setting("", doc="The ports DCC listens on, as 5000-5010 (for a router's forwarding); "
                                     "empty: any free one")
    dcc_address: str = Setting("", doc="The address DCC offers name (the one the outside sees, behind a "
                                       "router); empty: this end of the server's connection")


def settings() -> IrcData:
    """``SETTINGS.plugin_irc``, once the plugin has registered its section."""
    return cast(IrcData, getattr(SETTINGS, IrcData.name))


def highlight_words() -> tuple[str, ...]:
    return tuple(word.strip() for word in settings().highlights.split(",") if word.strip())


def data_folder() -> Path:
    """The plugin's data directory -- ``$XDG_DATA_HOME/navigator/plugin-data/irc``, what ``Plugin.data_dir``
    is -- made if need be: ``networks.toml`` and the logs.  Never Navigator's working directory."""
    from navigator.settings import data_dir

    folder = data_dir() / "plugin-data" / "irc"
    folder.mkdir(parents=True, exist_ok=True)
    return folder
