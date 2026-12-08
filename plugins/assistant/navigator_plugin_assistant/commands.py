"""The assistant plugin's commands, run from outside any widget (``host.register_command``)."""

from __future__ import annotations

from navkit.commands import Command


class ExplainFile(Command):
    """*Explain this file*: what the file under the cursor is, from Claude."""

    title = "Explain this file"


class SummariseFile(Command):
    """*Summarise this file*: the gist of the file under the cursor, from Claude."""

    title = "Summarise this file"


class CommandFromDescription(Command):
    """*Command from description*: a shell command for a task, put on the command line, not run."""

    title = "Command from description"
