"""Connection profiles: places on other drives kept by name
(:class:`~navigator.models.remote_profile.RemoteProfile`), for the *Link*
part of the Alt+F1/Alt+F2 box and Utilities > Navigator Link.

DN's ``SelectDrive`` listed the drives of the PC across the cable under
``LINK``; these are what stands there -- each a server, a user, a port and
the directory to open on.  No password is ever among them.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import PurePosixPath

from navkit.database import DATABASE

from navigator.lib.drives.location import Location, Site
from navigator.models.remote_profile import RemoteProfile

#: The path a location has before its drive says where home is: the panel
#: opens on the server's home directory.
HOME = PurePosixPath(".")


@dataclass
class Entry:
    """A profile's fields, apart from its row: what *Saved links* edits
    before OK writes the list back (:func:`store`)."""

    name: str
    scheme: str
    host: str
    user: str = ""
    port: int = 0
    path: str = ""
    #: SSH's: Remote shell's own ``ssh`` words (``RemoteProfile.options``).
    options: str = ""
    #: SSH's: the port forwards, one a line (``RemoteProfile.forwards``).
    forwards: str = ""


def profiles() -> list[RemoteProfile]:
    """Every profile, in the user's order."""
    return sorted(RemoteProfile.all(), key=lambda row: (row.seq, row.name))


def find(name: str) -> RemoteProfile | None:
    """The profile named *name*, or None."""
    return RemoteProfile.get(name=name)


def site_of(profile: RemoteProfile) -> Site:
    """The :class:`~navigator.lib.drives.location.Site` *profile* connects to: its scheme, login, host and
    port."""
    return Site(profile.scheme, profile.user, profile.host, profile.port)


def location_of(profile: RemoteProfile) -> Location:
    """Where *profile* opens: its directory, or the home directory there."""
    return Location(site_of(profile), PurePosixPath(profile.path) if profile.path else HOME)


def save(name: str, scheme: str, host: str, user: str = "", port: int = 0, path: str = "",
         options: str | None = None, forwards: str | None = None) -> RemoteProfile:
    """*name* kept as the profile for this place, replacing one of that name.
    *options* and *forwards* None keep a replaced one's (a box that does not
    show them)."""
    with DATABASE.transaction():
        row = find(name)
        if row is None:
            last = max((each.seq for each in RemoteProfile.all()), default=0)
            row = RemoteProfile.create(name=name, scheme=scheme, host=host, user=user, port=port,
                                       path=path, options=options or "", forwards=forwards or "",
                                       seq=last + 1)
        else:
            row.scheme, row.host, row.user, row.port, row.path = scheme, host, user, port, path
            if options is not None:
                row.options = options
            if forwards is not None:
                row.forwards = forwards
            row.save()
    return row


def remove(name: str) -> bool:
    """The profile named *name* deleted; whether there was one."""
    row = find(name)
    if row is None:
        return False
    row.delete()
    return True


def replace(old: str, name: str, scheme: str, host: str, user: str = "", port: int = 0,
            path: str = "", options: str | None = None, forwards: str | None = None) -> RemoteProfile:
    """The profile *old*, edited -- renamed to *name* if that differs, in the
    place it had.  A name another profile has already is that one's, and it
    goes: the one being edited takes its name.  *options* and *forwards* None
    keep its own: the Link box's F2 edits in ``ConnectDialog``, which has no
    such lines."""
    with DATABASE.transaction():
        row = find(old)
        if row is None:
            return save(name, scheme, host, user, port, path, options, forwards)
        if name != old:
            other = find(name)
            if other is not None:
                other.delete()
        row.name, row.scheme, row.host, row.user, row.port, row.path = name, scheme, host, user, port, path
        if options is not None:
            row.options = options
        if forwards is not None:
            row.forwards = forwards
        row.save()
    return row


def entries() -> list[Entry]:
    """Every profile as an :class:`Entry`, in the user's order."""
    return [Entry(row.name, row.scheme, row.host, row.user, row.port, row.path, row.options, row.forwards)
            for row in profiles()]


def forwards_for(site: Site) -> list:
    """The port forwards kept with *site*: the first profile's, in the
    user's order, that is this place -- scheme, user, host and port -- so a
    connection reached from the Link box, a saved desktop or the command line
    opens them as the link manager's *Connect* does.  None kept: ``[]``.
    On a thread: it reads the database.  A line that will not parse is left out."""
    from navigator.lib.drives import forwards

    for row in profiles():
        if site_of(row) == site and row.forwards.strip():
            return forwards.parse(row.forwards, strict=False)
    return []


def store(entries: list[Entry]) -> None:
    """The profiles made *entries*, in their order, in one transaction: a
    name no longer among them is gone, the rest updated or made."""
    with DATABASE.transaction():
        names = {entry.name for entry in entries}
        for row in RemoteProfile.all():
            if row.name not in names:
                row.delete()
        for seq, entry in enumerate(entries, 1):
            row = find(entry.name)
            if row is None:
                RemoteProfile.create(name=entry.name, scheme=entry.scheme, host=entry.host, user=entry.user,
                                     port=entry.port, path=entry.path, options=entry.options,
                                     forwards=entry.forwards, seq=seq)
                continue
            row.scheme, row.host, row.user, row.port, row.path, row.options, row.forwards, row.seq = (
                entry.scheme, entry.host, entry.user, entry.port, entry.path, entry.options, entry.forwards, seq)
            row.save()


def move(name: str, by: int) -> bool:
    """*name* one place up (*by* -1) or down (1) the list; False at its end."""
    with DATABASE.transaction():
        rows = profiles()
        index = next((i for i, row in enumerate(rows) if row.name == name), None)
        if index is None or not 0 <= index + by < len(rows):
            return False
        rows[index], rows[index + by] = rows[index + by], rows[index]
        for seq, row in enumerate(rows, 1):
            if row.seq != seq:
                row.seq = seq
                row.save()
    return True


__all__ = ["Entry", "HOME", "entries", "find", "forwards_for", "location_of", "move", "profiles", "remove", "replace", "save",
           "site_of", "store"]
