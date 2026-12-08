"""DOS Navigator's command line: a prompt, and a line that runs on Enter.

``TCommandLine`` (``CMDLINE.PAS``), one row directly above the key bar.  It is
an :class:`~navml.widgets.dialog.input_line.InputLine` in everything but three
respects, each of which is the original's:

* **It never holds the keyboard.**  DOS Navigator's line was ``ofPostProcess``
  and not selectable: it got the keys the focused panel left alone, which is
  every printable character and the editing keys a list has no use for.
  Here that is ``Shell.on_key``, which is where a key the panel declined walks
  up to -- so the caret is drawn here by ``Shell.cursor_position`` rather than
  by focus, and the line is never in anybody's tab order.
* **It paints its prompt** before the text, and scrolls the text in the room
  that is left.  No ``◄``/``►`` margins: the original scrolled silently.  The
  prompt is the shell's own, colours and all (``prompt_cells``), and DOS
  Navigator's ``<directory>>`` (``prompt``) only until the shell has printed
  one for the directory in front -- the one place this line is not the
  original's, whose ``SetDirShape`` ignored ``PROMPT``.
* **Esc clears it and Ctrl+E / Ctrl+X walk the command history**, the keys
  ``CMDLINE.PAS`` answers to while the panel eats Up and Down.

It also remembers when it last took a Backspace, so the panel can tell that a
Backspace arriving once the line is empty belongs to the same held key or
burst of taps that emptied it (:meth:`CommandLine.holds_backspace`) -- a
departure: DN's ``fmoBackGoesBack`` went up on the very next repeat, and
holding the key to clear a line climbed to the root.

Enter is not here.  It runs the line only while there is something on it and
belongs to the panel otherwise, which is a question about the line asked by a
key table -- ``ExecuteCommandLine`` in ``navigator/widgets/shell/commands.py``.
"""

from __future__ import annotations

from time import monotonic

from navkit.events import KeyEvent, MouseClickEvent
from navkit.reactive import reactive
from navkit.screen import Cell, Surface
from navkit.style import Style
from navml.history import HISTORY
from navml.widgets.dialog.input_line import InputLine

#: The history list the command line keeps, in :data:`~navml.history.HISTORY`.
HISTORY_ID = "command"

#: What ends a word for ``cmInsertName`` and for Ctrl+Left/Right
#: (``kbCtrlLeft``/``kbCtrlRight``): ``CMDLINE.PAS``'s ``Separators``, less
#: ``\\``, DOS's path separator and a POSIX shell's escape.
_SEPARATORS = set(":.,/[]+><|; ")

#: How long after the line took a Backspace another one still counts as the
#: same run of them, in seconds.  Longer than a terminal's auto-repeat delay
#: (250-600 ms is usual), so holding the key over a one-character line is
#: covered too; each Backspace swallowed starts the wait again.
BACKSPACE_RUN = 0.6


class CommandLine(InputLine):
    """A prompt and one line of input, above the key bar."""

    #: Kept left to right on a right-to-left screen (``Widget.mirrors``):
    #: a shell command and the prompt before it read left to right.
    mirrors = False

    #: Not a dialog control: keys reach it without the focus.
    accepts_focus = False

    #: What is painted before the text -- the active panel's directory and
    #: ``>``.  Bound by ``Shell``.
    prompt: str = reactive("")
    #: DN's ``Overwrite`` (``CMDLINE.PAS:302, 389``): typing replaces the
    #: character at the caret.  Ins toggles it while the line holds text (an
    #: empty line's Ins is the panel's, tagging); the session keeps it.
    overwrite: bool = reactive(False)
    #: DN's ``ltTimer`` (Alt+/): the prompt shown in ``{ }``, and how long each
    #: command took said once it is done (``Shell.command_finished``).
    timer: bool = reactive(False)

    #: The shell's prompt as cells, each in the style the shell asked for.
    #: Painted instead of ``prompt`` whenever it holds any.  Bound by ``Shell``.
    prompt_cells: tuple = reactive(())

    #: ``::prompt`` beside the input line's own parts.
    parts = ("prompt",)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        #: Where Ctrl+E / Ctrl+X have got to in the history, or -1 for the
        #: line the user is typing.
        self._recalled = -1
        #: The line as it was typed before the walk, given back past the
        #: newest entry -- and the text the walk last put there, to tell an
        #: edit (DN's ``StrModified``); None while not walking.
        self._draft = ""
        self._walked: str | None = None
        #: When the line last took a plain Backspace, by ``monotonic()``.
        self._backspaced_at = float("-inf")

    @property
    def _keep(self) -> int:
        """The most a prompt may take: a third of the row stays for text."""
        return max(0, self.width - max(1, self.width // 3))

    @property
    def shown_prompt(self) -> str:
        """The prompt, cut from the left so a third of the row stays for text --
        in ``{ }`` for the Timer type (DN's ``SetDirShape``), cut first so the
        braces always show."""
        prompt, keep = self.prompt, self._keep - (2 if self.timer else 0)
        if len(prompt) > keep:
            prompt = prompt[len(prompt) - max(0, keep) :]
        if self.timer:
            inner = prompt.rstrip()
            prompt = "{" + inner + "}" + prompt[len(inner):]
        return prompt

    @property
    def shown_cells(self) -> tuple[Cell, ...]:
        """The shell's prompt, cut from the left the same way, and in ``{ }``
        for the Timer type, the braces in the prompt's first colour."""
        cells, keep = self.prompt_cells, self._keep - (2 if self.timer else 0)
        if len(cells) > keep:
            cells = cells[len(cells) - max(0, keep) :]
            if cells and cells[0][0] == "":
                # The cut took the left half of a wide character.
                cells = ((" ", cells[0][1]),) + cells[1:]
        if self.timer and cells:
            end = len(cells)
            while end and cells[end - 1][0] == " ":
                end -= 1
            brace = cells[0][1]
            cells = (("{", brace),) + cells[:end] + (("}", brace),) + cells[end:]
        return cells

    def tooltip_at(self, x: int, y: int) -> str:
        """Over the prompt, the whole of it where it was cut from the left --
        a deep directory's start; elsewhere the line's own (:meth:`InputLine.tooltip_at`)."""
        if x < self.prompt_width:
            whole = "".join(char for char, _ in self.prompt_cells) if self.prompt_cells else self.prompt
            shown = "".join(char for char, _ in self.shown_cells) if self.prompt_cells else self.shown_prompt
            return whole.strip() if len(whole) > len(shown) else ""
        return super().tooltip_at(x, y)

    @property
    def prompt_width(self) -> int:
        """How many columns the prompt takes, whichever of the two is painted."""
        if self.prompt_cells:
            return len(self.shown_cells)
        return len(self.shown_prompt)

    @property
    def room(self) -> int:
        """The row less the prompt: every column, the last one included, as
        DN's (``CMDLINE.PAS:226-232``) -- the caret's room at the end of a long
        line is ``_follow_cursor``'s, which keeps it within this.  There is no
        length limit, a departure: DN's held 127 characters (``String[127]``),
        and a shell's command lines run longer."""
        return max(0, self.width - self.prompt_width)

    def clear(self) -> None:
        """Empties the line, forgetting any recalled command and the draft kept while walking the history."""
        self.value = ""
        self.cursor = self.first = 0
        self.anchor = None
        self._recalled = -1
        self._draft, self._walked = "", None

    def set_text(self, text: str) -> None:
        """Puts *text* on the line, the cursor after it and nothing selected."""
        self.value = text
        self.anchor = None
        self.cursor = len(text)

    def insert_name(self, name: str) -> None:
        """Type *name* at the caret as ``cmInsertName`` did (``CMDLINE.PAS``).

        A space goes after it, so the next name or argument can follow -- but
        not after a directory ending in ``/``, which the next name continues.
        And a space goes before it if the caret sits right after a word, so a
        name is never glued onto one.
        """
        text = name if name.endswith("/") else name + " "
        before = self.value[: self.cursor]
        if before and before[-1] not in _SEPARATORS:
            text = " " + text
        self.anchor = None
        self._replace_selection(text)

    def _delete_word_left(self) -> None:
        """Ctrl+Backspace, DN's ``#127`` (``CMDLINE.PAS:313-319``): the word
        before the caret, then the separators before it -- the other way
        round from Ctrl+Left, as DN had it.  A selection goes instead."""
        start, stop = self.selection
        if start != stop:
            self._replace_selection("")
            return
        at = self.cursor
        while at and self.value[at - 1] not in _SEPARATORS:
            at -= 1
        while at and self.value[at - 1] in _SEPARATORS:
            at -= 1
        if at != self.cursor:
            self.value = self.value[:at] + self.value[self.cursor:]
            self.cursor = at

    def _breaks_word(self, char: str) -> bool:
        """DN's ``Separators``: Ctrl+Left/Right stop at each ``/``, ``.``, ``;``..."""
        return char in _SEPARATORS

    def home(self) -> None:
        """The cursor to the line's start, the selection dropped."""
        self._move(0, False)

    def end(self) -> None:
        """The cursor to the line's end, the selection dropped."""
        self._move(len(self.value), False)

    def insert(self, text: str) -> None:
        """Type *text* at the caret, as though it had been typed."""
        self._replace_selection(text)

    # -- input ---------------------------------------------------------------

    async def on_key(self, event: KeyEvent) -> bool:
        if event.matches("escape"):
            if not self.value:
                return False
            self.clear()
            return True
        if event.matches("ctrl+e"):
            return self.recall(+1)
        if event.matches("ctrl+x"):
            return self.recall(-1)
        if event.key in ("up", "down", "enter", "tab"):
            return False
        if event.matches("ctrl+backspace"):
            self._delete_word_left()
            return True
        # DN's WordStar keys (``CMDLINE.PAS:304-305, 372-373, 391-392``): ^D a
        # character on, ^F a word on, Ctrl+Home/End as Home/End.  ^S and ^A,
        # a character and a word back, are Quick search and Select all here.
        moves = {"ctrl+d": lambda: self.cursor + 1, "ctrl+f": self._word_right,
                 "ctrl+home": lambda: 0, "ctrl+end": lambda: len(self.value)}
        for key, where in moves.items():
            if event.matches(key):
                self._move(where(), False)
                return True
        if event.matches("insert"):
            # Only here with text on the line: the panel steps aside then.
            self.overwrite = not self.overwrite
            return True
        if (self.overwrite and event.is_printable and event.char and len(event.char) == 1
                and not (event.ctrl or event.alt) and self.selection[0] == self.selection[1]
                and self.cursor < len(self.value)):
            # DN's overwrite: the character at the caret replaced, the caret on.
            at = self.cursor
            self.value = self.value[:at] + event.char + self.value[at + 1:]
            self.cursor = at + 1
            return True
        taken = await super().on_key(event)
        if taken and event.matches("backspace"):
            self._backspaced_at = monotonic()
        return taken

    def holds_backspace(self) -> bool:
        """Whether a Backspace now is still the run that went to this line.

        Asked by the panel before Backspace goes to the parent directory: True
        while the key keeps coming within :data:`BACKSPACE_RUN` of the last
        one the line took or swallowed, and each such call starts the wait
        again, so a held key stays swallowed however long it is held.
        """
        now = monotonic()
        if now - self._backspaced_at >= BACKSPACE_RUN:
            return False
        self._backspaced_at = now
        return True

    def walk_to(self, command: str) -> None:
        """*command* on the line with the history walk set to it, so Ctrl+E and
        Ctrl+X go on from there: Commands history's *Drop*, DN's ``CurString
        := DT.I`` (``HISTRIES.PAS:658``).  What was on the line is kept aside
        as the draft, as :meth:`recall` keeps it."""
        entries = HISTORY.entries(HISTORY_ID)
        self._draft = self.value
        self.set_text(command)
        if command in entries:
            self._recalled = entries.index(command)
            self._walked = command
        else:
            self._recalled, self._walked = -1, None

    def recall(self, step: int) -> bool:
        """Ctrl+E goes back a command, Ctrl+X forward, and past the newest
        gives back what was being typed -- and Shift+Up/Down from the panels
        (``RecallCommand``).

        DN's ``TCommandLine`` kept an edited line (``StrModified``) by adding
        it to the history (``AddCommand``) before stepping, the walk then
        starting again from the newest.  Here it is kept aside instead -- a
        departure: a line never run does not enter the history.  An edit
        since the last step (the text no longer what the walk put there)
        makes the line the draft and starts the walk again; moving the caret
        is no edit, and the walk goes on, as DN's did."""
        entries = HISTORY.entries(HISTORY_ID)
        if self._walked is None or self.value != self._walked:
            self._draft, self._recalled = self.value, -1
        index = self._recalled + step
        if index < -1 or index >= len(entries):
            return True
        self._recalled = index
        text = entries[index] if index >= 0 else self._draft
        self.set_text(text)
        self._walked = text
        return True

    @property
    def text_origin(self) -> int:
        return self.prompt_width

    async def on_mouse_click(self, event: MouseClickEvent) -> bool:
        """The input line's caret and selection, without its taking the focus:
        navml's mouse -- the caret, a drag's selection, a double click's word,
        a right click's Cut/Copy/Paste.  A departure: DN's line opened Commands
        history on a double click, stepped the caret by the half of the line
        right-clicked and ignored the prompt (``CMDLINE.PAS:262-279``); the
        menu and the word are worth more, and Alt+F8 opens the history."""
        return self.pointer(event)

    # -- painting ------------------------------------------------------------

    def cursor_position(self) -> tuple[int, int] | None:
        return self.caret_column(), 0

    def render(self, surface: Surface) -> None:
        if self.width < 1 or self.height < 1:
            return
        style = self.style
        surface.fill(0, 0, self.width, self.height, " ", style)
        if self.prompt_cells:
            for x, (char, cell) in enumerate(self.shown_cells):
                if char:
                    surface.set_cell(x, 0, char, _over(cell, style))
        else:
            surface.draw_text(0, 0, self.shown_prompt, self.part_style("prompt"))
        if self.room < 1:
            return
        self.paint_value(surface, self.prompt_width, self.room)


def _over(cell: Style, line: Style) -> Style:
    """A prompt cell's style, with what the shell left unsaid taken from the line.

    A cell the shell gave no colour is the terminal's default in a plain
    terminal, and the line's own colour is this one's default -- so it takes
    that whole, pinned palette included, keeping only the shell's attributes.
    A cell with a colour of its own keeps it and fills in the other half.
    """
    if cell.fg is None and cell.bg is None:
        return line.derive(
            bold=line.bold or cell.bold,
            italic=line.italic or cell.italic,
            underline=line.underline or cell.underline,
            reverse=line.reverse or cell.reverse,
        )
    return cell.derive(
        fg=line.fg if cell.fg is None else cell.fg,
        bg=line.bg if cell.bg is None else cell.bg,
    )
