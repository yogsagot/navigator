"""Connecting to a repository, the same for both tools: the snapshots listed,
a refused password turned into ``NeedPassword``, a good one kept when asked."""

from __future__ import annotations

from typing import Any

from navigator.lib.drives.location import Site
from navigator.lib.drives.sessions import Answers, NeedPassword

from navigator_plugin_backups.drive import BackupDrive, Refused


def connect_with(cls: type[BackupDrive], site: Site, answers: Answers) -> Any:
    from navigator.lib.drives import credentials

    if answers.password is None and not answers.tried_keyring:
        answers.tried_keyring = True
        answers.password = credentials.saved_password(site)
    drive = cls(site, password=answers.password)
    drive.command()  # DriveGone, saying so, when the tool is not installed
    try:
        drive.snapshots(fresh=True)
    except Refused as error:
        drive.close()
        raise NeedPassword(site, "", site.host, wrong=answers.password is not None) from error
    except BaseException:
        drive.close()
        raise
    if answers.save_password and answers.password:
        answers.keyring_refused = credentials.save_password(site, answers.password) or ""
    return drive
