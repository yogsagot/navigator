"""The Transfers window's list: one transfer a row, its progress drawn."""

from __future__ import annotations

from typing import Any

from navkit.i18n import tr
from navml.widgets.dialog.list_viewer import ListViewer

from navigator_plugin_irc.transfers import size_text

__all__ = ["TransferList", "row_of"]

def state_text(state: str) -> str:
    """A transfer's state as said -- each a literal, so the catalogues have it."""
    return {"waiting": tr("waiting"), "connecting": tr("connecting"), "done": tr("done"), "failed": tr("failed"),
            "cancelled": tr("cancelled")}.get(state, state)



def row_of(transfer: Any) -> str:
    """``<- file.txt  bob  45%  1.2 MB of 2.6 MB  310.0 KB/s`` -- or how it ended."""
    arrow = "<-" if transfer.direction == "get" else "->"
    total = size_text(transfer.size) if transfer.size else "?"
    progress = tr("{done} of {total}").format(done=size_text(transfer.done), total=total)
    if transfer.state == "running":
        percent = f"{transfer.fraction * 100:3.0f}%" if transfer.size else ""
        how = f"{percent}  {progress}  {size_text(transfer.speed())}/s"
    elif transfer.state == "failed":
        how = state_text("failed") + (": " + transfer.error if transfer.error else "")
    else:
        how = state_text(transfer.state) + ("  " + progress if transfer.state != "waiting" else "")
    return f"{arrow} {transfer.filename}  {transfer.nick}  {how}"


class TransferList(ListViewer):
    """Every transfer, oldest first."""

    def row_text(self, index: int, item: Any) -> str:
        return row_of(item)

    def row_tooltip(self, index: int, item: Any) -> str:
        return str(item.path)
