"""Utilities > SSH, FTP, SMB and GVfs/KIO link, a plugin's protocol, and Remote shell: one
protocol's connection manager each."""

from navigator.widgets.drives.link_manager.link_manager import (
    FAMILIES,
    LinkManagerDialog,
    entries_for,
    family_of,
    location_of,
    schemes_of,
    sftp_entries,
)

__all__ = ["FAMILIES", "LinkManagerDialog", "entries_for", "family_of", "location_of", "schemes_of", "sftp_entries"]
