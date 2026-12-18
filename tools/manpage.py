#!/usr/bin/env python3
"""Write ``packaging/share/man/nav.1``, the ``nav`` command's manual page.

    ./venv/bin/python tools/manpage.py          # write it
    ./venv/bin/python tools/manpage.py --check  # exit 1 when it is stale

The options and the ``nav plugin`` verbs are read from the two argument
parsers themselves (``navigator.__main__.argument_parser`` and
``navigator.lib.plugins.cli.parser``), so the page cannot say other than
``--help`` does.  The prose around them -- what Navigator is, the keys to
start with, its files, the environment -- is written here.

The defaults ``--config`` and ``--database`` name come from ``$HOME`` and the
``XDG_*`` variables of whoever runs this; they are taken under a placeholder
home and printed as ``~/...``, so the page is the same on every machine.
The ``.TH`` line carries no version or date for the same reason: the page
would go stale with every release otherwise.
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "packaging" / "share" / "man" / "nav.1"

#: The home the defaults are computed under, written back as ``~``.
_HOME = "/nonexistent-manpage-home"


def roff(text: str) -> str:
    """*text* safe in a roff line: backslashes escaped, `quoted' words bold,
    non-ASCII escaped, and a line that would start with a control character guarded."""
    text = text.replace("\\", "\\e")
    text = re.sub(r"`([^`']+)'", r"\\fB\1\\fR", text)
    # An option named in the prose (`--glyphs nerd') takes the minus sign too.
    text = re.sub(r"(?<![\w-])(--?)(?=[a-z])", lambda match: "\\-" * len(match.group(1)), text)
    # troff reads bytes: anything past ASCII as its Unicode escape, which every
    # man reader (groff, mandoc) understands without preconv.
    text = "".join(char if ord(char) < 128 else f"\\[u{ord(char):04X}]" for char in text)
    lines = []
    for line in text.splitlines():
        lines.append("\\&" + line if line.startswith((".", "'")) else line)
    return "\n".join(lines)


def flag(text: str) -> str:
    """An option or a metavariable, its dashes the minus sign roff wants."""
    return text.replace("-", "\\-")


def option_heading(action: argparse.Action) -> str:
    """How one option is introduced: ``-e``, ``--edit`` *FILE*, the choices of
    a closed set, ``--[no-]dim-modal`` for a boolean pair."""
    if isinstance(action, argparse.BooleanOptionalAction):
        names = [name for name in action.option_strings if not name.startswith("--no-")]
        return ", ".join("\\fB" + flag(name.replace("--", "--[no-]", 1)) + "\\fR" for name in names)
    if action.nargs == 0:
        value = ""
    elif action.choices:
        value = " {" + ",".join(str(choice) for choice in action.choices) + "}"
    else:
        value = " \\fI" + flag(action.metavar or action.dest.upper()) + "\\fR"
    return ", ".join("\\fB" + flag(name) + "\\fR" + value for name in action.option_strings)


def options(parser: argparse.ArgumentParser) -> list[str]:
    """The ``.TP`` paragraphs of *parser*'s options, in its own order."""
    out = []
    for action in parser._actions:
        if not action.option_strings or action.help == argparse.SUPPRESS or action.dest == "help":
            continue
        help_text = action.help or ""
        if "%(default)" in help_text:
            help_text = help_text % {"default": action.default}
        out += [".TP", option_heading(action), roff(help_text.replace(_HOME, "~"))]
    return out


def positionals(parser: argparse.ArgumentParser) -> list[str]:
    """The ``.TP`` paragraphs of *parser*'s positional arguments."""
    out = []
    for action in parser._actions:
        if action.option_strings or isinstance(action, argparse._SubParsersAction):
            continue
        out += [".TP", "\\fI" + (action.metavar or action.dest).upper() + "\\fR", roff(action.help or "")]
    return out


def plugin_verbs(parser: argparse.ArgumentParser) -> list[str]:
    """``nav plugin``'s verbs, each with its arguments and options."""
    verbs = next(action for action in parser._actions if isinstance(action, argparse._SubParsersAction))
    helps = {choice.dest: choice.help for choice in verbs._choices_actions}
    out = []
    for name, sub in verbs.choices.items():
        words = []
        for action in sub._actions:
            if action.option_strings or action.dest == "help":
                continue
            word = "\\fI" + (action.metavar or action.dest).upper() + "\\fR"
            if action.nargs in ("?", "*"):
                word = "[" + word + ("\\ ..." if action.nargs == "*" else "") + "]"
            words.append(word)
        out += [".TP", "\\fBnav plugin " + name + "\\fR" + "".join(" " + word for word in words),
                roff(helps.get(name) or "")]
        for action in sub._actions:
            if action.option_strings and action.dest != "help":
                out += [".RS", ".TP", option_heading(action), roff(action.help or ""), ".RE"]
    return out


HEAD = r""".\" Written by tools/manpage.py from nav's argument parsers; do not edit.
.TH NAV 1 "" "Navigator" "User Commands"
.SH NAME
nav \- Navigator, a recreation of the DOS Navigator two-panel file manager
.SH SYNOPSIS
.B nav
[\fIOPTION\fR]... [\fILEFT\fR [\fIRIGHT\fR]]
.br
.B nav plugin
[\fB\-\-config\fR \fIPATH\fR] [\fB\-\-index\fR \fIURL\fR] \fIVERB\fR [\fIARGUMENT\fR]...
.SH DESCRIPTION
Navigator recreates DOS Navigator, the orthodox file manager, for POSIX
terminals: a desktop of overlapping windows over an always-present console,
two directory panels, the menu bar, the function-key bar, DOS Navigator's
viewer, editor, file operations, trees and colour schemes.
Directories may be on the disk, on a server over SFTP, inside an archive,
in the Trash, or wherever a plugin reaches.
.PP
Without arguments both panels open in the current directory, or as the
saved desktop left them.
\fILEFT\fR and \fIRIGHT\fR name the directories the two panels open
instead; either may be an address such as
\fBsftp://user@host/dir\fR.
.SH ARGUMENTS
"""

KEYS = r""".SH KEYS
A few to start with; \fBF1\fR opens Help, which describes every one, and
\fBF10\fR opens the menu, where every command is found with its key.
.TP
\fBTab\fR
Switch between the panels.
.TP
\fBEnter\fR
Enter a directory or an archive, run a program, or run the command line.
.TP
\fBF3\fR, \fBF4\fR
View or edit the file under the cursor.
.TP
\fBF5\fR, \fBF6\fR, \fBF7\fR, \fBF8\fR
Copy, rename or move, make a directory, erase.
.TP
\fBInsert\fR
Tag a file.
.TP
\fBCtrl+O\fR
Show the console: the output of the programs run from the command line.
.TP
\fBAlt+X\fR
Quit.
"""

TAIL = r""".SH FILES
Settings live in \fI$XDG_CONFIG_HOME/navigator/\fR
(\fI~/.config/navigator/\fR without it):
.TP
\fInavigator.ini\fR
The settings, written with their defaults on the first start and rewritten
by the Options setup dialogs.
A command-line option wins over it for that session and is never written back.
.TP
\fIkeybindings.ini\fR
Every key binding (Options > Configuration > Key bindings).
.TP
\fIextensions.ini\fR, \fIviewers.ini\fR, \fIeditors.ini\fR, \fIquickrun.ini\fR
What Enter, F3, F4 and Ctrl+Shift+F1...F10 run for a file.
.TP
\fImenu.ini\fR
F2's user menu; a \fI.navigator-menu.ini\fR in a panel's directory or
above it wins there.
.TP
\fIhighlight.ini\fR, \fImacros.ini\fR
Syntax highlighting by file name, and the editor's macros.
.TP
\fIpalettes/\fR, \fIthemes/\fR, \fIkeymaps/\fR, \fIlocales/\fR, \fIplugins/\fR
Changed colours, stored themes, key binding sets, translations and plugins
of the user's own.
.PP
Histories, bookmarks and the saved desktop are kept in
\fI$XDG_STATE_HOME/navigator/navigator.db\fR
(\fI~/.local/state/navigator/\fR without it), with \fIerrors.log\fR beside it.
Plugins installed by \fBnav plugin install\fR go into
\fI$XDG_DATA_HOME/navigator/plugins/\fR
(\fI~/.local/share/navigator/\fR without it).
.SH ENVIRONMENT
.TP
\fBXDG_CONFIG_HOME\fR, \fBXDG_STATE_HOME\fR, \fBXDG_DATA_HOME\fR, \fBXDG_CACHE_HOME\fR
Where the files above are kept.
.TP
\fBSHELL\fR
The shell the console and the command line run.
.TP
\fBLANG\fR, \fBLC_ALL\fR, \fBLC_MESSAGES\fR
The language spoken when neither \fB\-\-language\fR nor the settings file
names one, and the terminal's character set when \fB\-\-charset\fR does not.
.TP
\fBTERM\fR
What the terminal is taken to be, before it is asked.
.TP
\fBNAVKIT_COLORS\fR, \fBNAVKIT_GLYPHS\fR, \fBNAVKIT_GRAPHICS\fR, \fBNAVKIT_CHARSET\fR, \fBNAVKIT_PALETTE\fR, \fBNAVKIT_BIDI\fR
Override what is detected about the terminal, as the options of the same
names do; an option wins over the variable.
.SH EXIT STATUS
0 when Navigator quits normally; 1 when it stops on an unexpected error
with \fB\-\-on\-error crash\fR; 2 on a command line it cannot read.
.SH SEE ALSO
Help (\fBF1\fR) inside Navigator, in its user's language;
.UR https://navigatorfm.org/
the website
.UE ,
which carries the same pages.
.SH BUGS
.UR https://github.com/yogsagot/navigator/issues
.UE
"""


def page() -> str:
    """The whole page."""
    os.environ["HOME"] = _HOME
    for name in ("XDG_CONFIG_HOME", "XDG_STATE_HOME", "XDG_DATA_HOME", "XDG_CACHE_HOME"):
        os.environ.pop(name, None)
    sys.path.insert(0, str(ROOT))
    from navigator.__main__ import argument_parser
    from navigator.lib.plugins import cli

    nav = argument_parser()
    plugin = cli.parser()
    lines = [HEAD.rstrip("\n"), *positionals(nav), ".SH OPTIONS", ".TP", "\\fB\\-h\\fR, \\fB\\-\\-help\\fR",
             "Print the options and exit."]
    lines += options(nav)
    lines += [".SH PLUGINS", roff(plugin.description or ""), ".PP", "Its own options, before the verb:"]
    lines += options(plugin)
    lines += [".PP", "The verbs:"]
    lines += plugin_verbs(plugin)
    lines += [KEYS.rstrip("\n"), TAIL.rstrip("\n")]
    return "\n".join(lines) + "\n"


def main() -> int:
    """Write the page, or with ``--check`` say whether it is stale."""
    arguments = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    arguments.add_argument("--check", action="store_true", help="exit 1 when the page is stale, writing nothing")
    check = arguments.parse_args().check
    text = page()
    if check:
        if not OUT.exists() or OUT.read_text() != text:
            print(f"{OUT.relative_to(ROOT)} is stale: run tools/manpage.py", file=sys.stderr)
            return 1
        return 0
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text)
    print(OUT.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
