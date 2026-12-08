"""The ``▐↓▌`` beside a date line, and the calendar it drops.

Not DOS Navigator's, which had no calendar, but Turbo Vision's: the
``TCalendarView`` of Borland's TVDEMO -- the month and year on the top row
between two arrows that turn the month, the weekday names under it, and the
days in a grid of six weeks.  What it adds is a cursor, because the demo's
calendar only looked and this one chooses.

* **The button is :class:`History`'s three cells**, and finds its line the
  same way.  It reads the line's text by its ``date_format`` (``strftime``'s
  spelling, ``%d-%m-%Y`` unless told) and opens on that day, or on today when
  the line holds none; choosing writes the day back in the same format.
* **Alt+Down in the line drops the calendar**, as a click does.  **Up and
  Down in the line step the date** (:meth:`DateButton.step`) by the value of
  the place under the caret -- a day or ten on the day, a month or ten on the
  month, a year to a thousand on the year -- carrying as a calendar does:
  ``31-10`` and a day is ``01-11``, ``31-01`` and a month is ``28-02``.  A
  line that does not read as a date yet starts from today.
* **The keys**: the arrows move a day or a week, PgUp and PgDn a month,
  Ctrl+PgUp and Ctrl+PgDn a year, Home and End to the month's first and last
  day, ``T`` to today.  Enter or Space chooses; Esc leaves the line as it was.
* **The mouse**: a click on a day chooses it, a click on an arrow or the
  wheel turns the month.
* **The month and the year are picked too.**  A click on either in the top
  row drops a list of them over it -- the twelve months, or two hundred years
  around the one shown -- that typing searches as a choices list does, so
  ``19`` finds the nineteen-hundreds.  From the keys, ``M`` and ``Y`` drop
  them, and Tab and Shift+Tab move between the days, the month and the year:
  on the month or the year, Left and Right step it, Enter or Down drops
  its list, and Home and End go to January and December -- on the year, to
  its first day and its last.  A pick puts the keys back on the days, so Enter then chooses.
* **The day under the cursor is spelled under the weeks** in the line's
  ``date_format``, so the calendar says what choosing will write -- a row
  the drop-down has and a view given no format (the *Calendar* window)
  does not.  A ``compact`` view paints only the weeks the month has and
  puts that row right under them.
* **Another calendar** (:mod:`navml.calendars`): ``system`` puts the grid
  in it -- its months, their lengths, its month and year lists, PgUp and PgDn
  turning its months and Ctrl+PgUp and Ctrl+PgDn its years.  The Gregorian is
  the default, and the drop-down's stays it, since it writes a ``strftime``
  line.  ``day`` is a ``date`` whatever the calendar, so the row under the
  weeks spells it Gregorian by its ``date_format`` in any -- or, given a
  ``label``, in that calendar (``19 Heshvan 5787``), whichever the grid's.
* **Weeks start on Monday**, ISO's order, where TVDEMO's started on Sunday;
  ``first_weekday`` says otherwise for one view, and
  ``CalendarView.default_first_weekday`` for every view made after -- an
  application with a setting for it replaces that on the class (Navigator's
  ``Shell`` does).  Today is marked in the ``today`` state.
"""

from __future__ import annotations

import calendar as _calendar
import datetime
import os
from typing import Any

from navkit import commands
from navkit.bidi import display_width, fit_cells
from navkit.events import KeyEvent, MouseClickEvent
from navkit.glyphs import GLYPHS_UNICODE
from navkit.i18n import tr, tr_n
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.tooltip import with_keys
from navkit.widget import Widget

from navml.calendars import GREGORIAN, CalendarSystem, gregorian_month_names
from navml.calendars import system as calendar_system
from navml.component import take_declared
from navml.widgets.dialog.commands import (
    ChooseMonth,
    ChooseYear,
    GoToToday,
    NextMonth,
    NextYear,
    PreviousMonth,
    PreviousYear,
)
from navml.widgets.dialog.drop_down import DropDown
from navml.widgets.dialog.history import History, HistoryList
from navml.widgets.dialog.masked_line.masked_line import spans

#: The month arrows, and what an ASCII terminal gets instead.
ARROWS = {"dos": "◄►", "ascii": "<>"}


#: What Tab steps through: the grid, then the top row's two halves.
SECTIONS = ("days", "month", "year")

#: How many years either side of the one shown the year list offers.
YEARS_AROUND = 100

#: The fewest weeks a :attr:`CalendarView.compact` view paints, so a month of
#: a week or two (the Ethiopian Pagume) does not fold the view up.
LEAST_WEEKS = 4


def month_names() -> list[str]:
    """The twelve months, January first, in the current language."""
    return gregorian_month_names()


def weekday_names() -> list[str]:
    """The seven weekdays' two-letter names, Monday first, in the current language."""
    return [tr("Mo"), tr("Tu"), tr("We"), tr("Th"), tr("Fr"), tr("Sa"), tr("Su")]


def weekday_full_names() -> list[str]:
    """The seven weekdays' whole names, Monday first, in the current language."""
    return [tr("Monday"), tr("Tuesday"), tr("Wednesday"), tr("Thursday"), tr("Friday"), tr("Saturday"),
            tr("Sunday")]


class _Choice:
    """What a dropped month or year list calls back: a :class:`HistoryList`
    asks its button for nothing but ``choose``."""

    def __init__(self, choose: Any) -> None:
        self.choose = choose


def add_months(day: datetime.date, months: int) -> datetime.date:
    """*day*, *months* on, on the same day of the month or the last one there is."""
    index = day.year * 12 + day.month - 1 + months
    year, month = divmod(index, 12)
    month += 1
    last = _calendar.monthrange(year, month)[1]
    return day.replace(year=year, month=month, day=min(day.day, last))


class CalendarView(Widget):
    """A month of days with a cursor on one of them: TVDEMO's ``TCalendarView``.

    What :class:`Calendar` drops and Navigator's *Calendar* window holds.  It
    moves and pages and picks a month or a year, and paints itself :attr:`inset`
    cells in from its edges -- one for the drop-down, which draws its frame
    there, none in a window, whose frame is the window's.  Enter, Space and a
    click on a day call :meth:`picked`, which is the drop-down's choice and
    nothing here; Esc is not this view's.
    """

    #: Three columns a day, seven days and a blank either side.
    WIDTH = 22
    #: The month row, the weekday row and six weeks.
    HEIGHT = 8
    #: And the row under them that spells the day, with a :attr:`date_format`.
    SPELLED_HEIGHT = HEIGHT + 1

    #: How far in from each edge the month is painted.
    inset = 0

    parts = ("title", "arrow", "weekday", "day")

    #: The day the cursor is on; the month shown is its month.
    day: datetime.date = reactive(datetime.date(2000, 1, 1))
    #: The first column's weekday: 0 is Monday, 6 is Sunday.
    first_weekday: int = reactive(0)

    @staticmethod
    def default_first_weekday() -> int:
        """What a new view's :attr:`first_weekday` is: ISO's Monday.  The
        library knows no country, so an application that keeps one replaces
        this on the class."""
        return 0
    #: Where the keys are: the ``days``, or the top row's ``month`` or ``year``.
    section: str = reactive("days")
    #: How the day under the cursor is spelled on the row under the weeks,
    #: in ``strftime``'s directives; empty, there is no such row.
    date_format: str = reactive("")
    #: The calendar the grid is in, by its key in ``navml.calendars.SYSTEMS``.
    system: str = reactive("gregorian")
    #: The calendar the row under the weeks spells the day in, by its key;
    #: empty or the Gregorian, by :attr:`date_format`.
    label: str = reactive("")
    #: Only the weeks the month has (:meth:`rows`), the spelled row right
    #: under them, where a view otherwise keeps six whatever the month.
    compact: bool = reactive(False)

    #: What pages and picks, wherever the keys are: commands, so the *Calendar*
    #: window's menu shows them and Key bindings rebinds them.  The arrows,
    #: Home, End, Enter and Tab mean something different in each section and
    #: stay :meth:`on_key`'s.
    keys = {
        "pageup": PreviousMonth,
        "pagedown": NextMonth,
        "ctrl+pageup": PreviousYear,
        "ctrl+pagedown": NextYear,
        "m": ChooseMonth,
        "shift+m": ChooseMonth,
        "y": ChooseYear,
        "shift+y": ChooseYear,
        "t": GoToToday,
        "shift+t": GoToToday,
    }

    def __init__(self, day: datetime.date | None = None, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.day = day or datetime.date.today()
        self.first_weekday = type(self).default_first_weekday()

    # -- the model -----------------------------------------------------------

    @property
    def calendar(self) -> CalendarSystem:
        """The calendar the grid is in -- the Gregorian on a day the chosen
        one does not know (the Chinese before 1901 and after 2099), so the
        month is still shown and paging back into its years returns to it."""
        calendar = calendar_system(self.system)
        return calendar if calendar.holds(self.day) else GREGORIAN

    def labelled(self) -> CalendarSystem | None:
        """The calendar the row under the weeks spells the day in, if not the
        Gregorian -- which it is again on a day that calendar does not know."""
        calendar = calendar_system(self.label) if self.label else GREGORIAN
        return calendar if calendar is not GREGORIAN and calendar.holds(self.day) else None

    def spelled(self) -> str:
        """The row under the weeks: the day in :attr:`label`'s calendar, else
        by :attr:`date_format`; empty, no row."""
        calendar = self.labelled()
        if calendar is not None:
            return calendar.spell(self.day)
        return self.day.strftime(self.date_format) if self.date_format else ""

    def weeks(self) -> list[list[datetime.date | None]]:
        """The month shown, as six weeks of seven, None outside it."""
        days = self.calendar.month_days(self.day)
        lead = (days[0].weekday() - self.first_weekday) % 7
        cells: list[datetime.date | None] = [None] * lead + list(days)
        cells += [None] * (42 - len(cells))
        return [cells[row * 7:row * 7 + 7] for row in range(6)]

    def rows(self) -> int:
        """How many weeks are painted: six, or for a :attr:`compact` view the
        month's own, at least :data:`LEAST_WEEKS`."""
        if not self.compact:
            return 6
        return max(LEAST_WEEKS, sum(1 for week in self.weeks() if any(week)))

    def move(self, days: int) -> None:
        """Move the day *days* on (back when negative); nothing past the dates a ``date`` holds."""
        try:
            self.day = self.day + datetime.timedelta(days=days)
        except OverflowError:
            pass

    def turn(self, months: int) -> None:
        """*months* on in the grid's calendar; nothing past the years a date holds."""
        try:
            self.day = self.calendar.add_months(self.day, months)
        except ValueError:
            pass

    def turn_years(self, years: int) -> None:
        """*years* on in the grid's calendar -- not twelve months in one with
        thirteen in a year."""
        try:
            self.day = self.calendar.add_years(self.day, years)
        except ValueError:
            pass

    def go_to_month(self, month: int) -> None:
        """Month *month* of the year shown, on the same day or its last one."""
        calendar = self.calendar
        year, _, number = calendar.from_date(self.day)
        try:
            self.day = calendar.to_date(year, month, min(number, calendar.days_in_month(year, month)))
        except ValueError:
            pass

    def set_month(self, month: int) -> None:
        """A month picked from the list: shown, and the keys back on the days."""
        self.go_to_month(month)
        self.section = "days"

    def set_year(self, year: int) -> None:
        """A year picked from the list: shown, and the keys back on the days."""
        self.turn_years(year - self.calendar.from_date(self.day)[0])
        self.section = "days"

    # -- the top row ---------------------------------------------------------

    def title_spans(self) -> tuple[tuple[int, str], tuple[int, str]]:
        """Where the month's name and the year are painted, and what they say."""
        inner = self.width - 2 * self.inset
        # Between the arrows, with a blank inside each.
        month, year = self.calendar.title(self.day, inner - 6)
        start = self.inset + max(0, (inner - display_width(month) - 1 - display_width(year)) // 2)
        return (start, month), (start + display_width(month) + 1, year)

    def drop(self, section: str) -> HistoryList | None:
        """Drop the month list or the year list over its name, on the one shown."""
        app = self.application
        if app is None:
            return None
        self.section = section
        calendar = self.calendar
        shown, month, _ = calendar.from_date(self.day)
        if section == "month":
            items = calendar.month_names(shown)
            current = month - 1
            chosen = lambda text: self.set_month(items.index(text) + 1)  # noqa: E731
        else:
            lowest, highest = calendar.years()
            first = max(lowest, shown - YEARS_AROUND)
            last = min(highest, shown + YEARS_AROUND)
            items = [calendar.year_label(year) for year in range(first, last + 1)]
            current = max(0, shown - first)
            chosen = lambda text: self.set_year(first + items.index(text))  # noqa: E731
        window = HistoryList(_Choice(chosen))
        window.items = items
        window.cursor = current
        window.type_to_search = True
        # Over its own name, from the top row down, one column out each side
        # and room for the scroll bar; pushed in from the screen's edges.
        (mx, _), (yx, _) = self.title_spans()
        ox, oy = self.offset()
        widest = max(display_width(item) for item in items)
        # Wide enough for `` Search: 1985 `` on its bottom edge as well.
        width, height = max(widest + 3, 16), min(len(items) + 2, 14)
        root = app.root
        x = ox + self.x + (mx if section == "month" else yx) - 1
        y = oy + self.y + self.inset - 1
        x = max(0, min(x, root.width - width))
        y = max(0, min(y, root.height - height))
        window.pin_rect(x, y, width, height)
        app.overlay(window)
        return window

    def picked(self) -> None:
        """Enter, Space or a click on a day: nothing, for a view that only shows."""

    # -- input ---------------------------------------------------------------

    async def on_key(self, event: KeyEvent) -> bool:
        day = self.day
        section = self.section
        if event.matches("tab", "shift+tab"):
            step = -1 if event.shift else 1
            self.section = SECTIONS[(SECTIONS.index(section) + step) % len(SECTIONS)]
        elif section != "days":
            # The month or the year: stepped, or its list dropped.
            months = 1 if section == "month" else 12
            if event.matches("enter", "space", "down"):
                self.drop(section)
            elif event.matches("left"):
                self.turn(-months)
            elif event.matches("right"):
                self.turn(months)
            elif event.matches("home", "end"):
                # The year's first or last month; on the year, its first or
                # last day.
                calendar = self.calendar
                year = calendar.from_date(day)[0]
                month = calendar.months_in_year(year) if event.matches("end") else 1
                if section == "month":
                    self.go_to_month(month)
                else:
                    number = calendar.days_in_month(year, month) if event.matches("end") else 1
                    try:
                        self.day = calendar.to_date(year, month, number)
                    except ValueError:
                        pass
            else:
                # Passed on, as the days pass on what they do not use: Esc
                # closes the *Calendar* window from the month or the year too.
                return False
        elif event.matches("enter", "space"):
            self.picked()
        elif event.matches("left"):
            self.move(-1)
        elif event.matches("right"):
            self.move(1)
        elif event.matches("up"):
            self.move(-7)
        elif event.matches("down"):
            self.move(7)
        elif event.matches("home"):
            self.day = self.calendar.month_days(day)[0]
        elif event.matches("end"):
            self.day = self.calendar.month_days(day)[-1]
        else:
            return False
        return True

    async def on_previous_month(self, command: PreviousMonth) -> bool:
        """Show the previous month."""
        self.turn(-1)
        return True

    async def on_next_month(self, command: NextMonth) -> bool:
        """Show the next month."""
        self.turn(1)
        return True

    async def on_previous_year(self, command: PreviousYear) -> bool:
        """Show the previous year."""
        self.turn_years(-1)
        return True

    async def on_next_year(self, command: NextYear) -> bool:
        """Show the next year."""
        self.turn_years(1)
        return True

    async def on_choose_month(self, command: ChooseMonth) -> bool:
        """Drop the list of months."""
        self.drop("month")
        return True

    async def on_choose_year(self, command: ChooseYear) -> bool:
        """Drop the list of years."""
        self.drop("year")
        return True

    async def on_go_to_today(self, command: GoToToday) -> bool:
        """Go to today, on the days."""
        self.day = datetime.date.today()
        self.section = "days"
        return True

    def key_hints(self) -> list[tuple[str, str]]:
        """PgUp and PgDn, which turn the month, Ctrl+PgUp and Ctrl+PgDn the
        year, M and Y, which drop their lists, and T, today -- for the key bar, which
        shows a table's function keys alone; spelled as they are bound now,
        each pair as one hint (``^PgUp/Dn``, ``M/Y``) so the bar still
        has room for the rest."""
        app = self.application
        if app is None:
            return []
        hints = []
        for back, on, caption in ((PreviousMonth, NextMonth, tr("Month")), (PreviousYear, NextYear, tr("Year")),
                                  (ChooseMonth, ChooseYear, tr("Choose")), (GoToToday, None, tr("Today"))):
            keys = [commands.key_label(key) for key in (commands.key_for(app, back, self),
                                                         commands.key_for(app, on, self) if on else None) if key]
            if len(keys) == 2:
                # The modifiers both keys share said once, and the start of the
                # name they share: ``Ctrl-PgUp/Dn``.
                first, second = keys
                shared = first.rpartition("-")[0]
                if shared and second.startswith(shared + "-"):
                    second = second[len(shared) + 1:]
                name = first.rpartition("-")[2]
                common = len(os.path.commonprefix([name, second]))
                if 0 < common < min(len(name), len(second)):
                    second = second[common:]
                keys = [f"{first}/{second}"]
            if keys:
                # Ctrl as a caret, the old ``^PgUp`` -- room on the bar for F1 and F10.
                label = keys[0]
                hints.append(("^" + label[len("Ctrl-"):] if label.startswith("Ctrl-") else label, caption))
        return hints

    def tooltip_at(self, x: int, y: int) -> str:
        """A day spelled out whole -- its weekday, its ISO week, how far from
        today -- which the grid's two-letter columns do not; what the top
        row's arrows and names do, with their keys."""
        app = self.application

        def keyed(text: str, command: Any) -> str:
            key = commands.key_for(app, command, self) if app is not None else None
            return with_keys(text, commands.key_label(key) if key else "")

        inset, top = self.inset, y == self.inset
        (mx, month), (yx, year) = self.title_spans()
        if top and inset <= x <= inset + 2:
            return keyed(tr("The month before"), PreviousMonth)
        if top and self.width - inset - 3 <= x <= self.width - inset - 1:
            return keyed(tr("The month after"), NextMonth)
        if top and mx <= x < mx + display_width(month):
            return keyed(tr("A click chooses the month"), ChooseMonth)
        if top and yx <= x < yx + display_width(year):
            return keyed(tr("A click chooses the year"), ChooseYear)
        if y == inset + 1 and inset <= x < inset + 3 * 7:
            return weekday_full_names()[(self.first_weekday + (x - inset) // 3) % 7]
        day = self.day_at(x, y)
        if day is None:
            return super().tooltip_at(x, y)
        spelled = day.strftime(self.date_format) if self.date_format else day.isoformat()
        lines = [tr("{weekday}, {date}, week {week}").format(
            weekday=weekday_full_names()[day.weekday()], date=spelled, week=day.isocalendar()[1])]
        labelled = self.labelled()
        for calendar in dict.fromkeys((self.calendar, labelled or self.calendar)):
            note = calendar.note(day)
            if note:
                lines.append(note)
        away = (day - datetime.date.today()).days
        if away == 0:
            lines.append(tr("Today"))
        elif away > 0:
            lines.append(tr_n("{n} day from today", "{n} days from today", away))
        else:
            lines.append(tr_n("{n} day ago", "{n} days ago", -away))
        return "\n".join(lines)

    def tooltip_anchor(self) -> tuple[int, int]:
        """The cursor's day, or the month's or the year's name while the keys are there."""
        (mx, _month), (yx, _year) = self.title_spans()
        if self.section == "month":
            return mx, self.inset
        if self.section == "year":
            return yx, self.inset
        for row, week in enumerate(self.weeks()):
            if self.day in week:
                return self.inset + week.index(self.day) * 3 + 1, self.inset + 2 + row
        return super().tooltip_anchor()

    def day_at(self, x: int, y: int) -> datetime.date | None:
        """The day painted at *x*, *y*, if any."""
        inset = self.inset
        row, column = y - inset - 2, (x - inset) // 3
        if not (0 <= row < 6 and 0 <= column < 7 and inset <= x < inset + 3 * 7):
            return None
        return self.weeks()[row][column]

    async def on_mouse_click(self, event: MouseClickEvent) -> bool:
        if event.is_wheel:
            self.turn(-1 if event.button == "wheel_up" else 1)
            return True
        if event.action != "press" or event.button != "left":
            return True
        (mx, month), (yx, year) = self.title_spans()
        inset, top = self.inset, event.y == self.inset
        if top and inset <= event.x <= inset + 2:
            self.turn(-1)
        elif top and self.width - inset - 3 <= event.x <= self.width - inset - 1:
            self.turn(1)
        elif top and mx <= event.x < mx + display_width(month):
            self.drop("month")
        elif top and yx <= event.x < yx + display_width(year):
            self.drop("year")
        else:
            day = self.day_at(event.x, event.y)
            if day is not None:
                self.day = day
                self.picked()
        if self.can_focus and self.application is not None and self.application.focused is not self:
            self.focus()
        return True

    # -- painting ------------------------------------------------------------

    def render(self, surface: Surface) -> None:
        inset = self.inset
        if self.width < 2 * inset + 2 or self.height < 2 * inset + 2:
            return
        if inset:
            surface.draw_box(0, 0, self.width, self.height, self.style,
                             charset=self.box_charset(), fill=" ")
        else:
            surface.fill(0, 0, self.width, self.height, " ", self.style)
        day = self.day
        arrows = ARROWS["dos" if self.glyphs >= GLYPHS_UNICODE else "ascii"]
        arrow = self.part_style("arrow")
        surface.draw_text(inset + 1, inset, arrows[0], arrow)
        surface.draw_text(self.width - inset - 2, inset, arrows[1], arrow)
        (mx, month), (yx, year) = self.title_spans()
        surface.draw_text(mx, inset, month, self.part_style("title", selected=self.section == "month"))
        surface.draw_text(yx, inset, year, self.part_style("title", selected=self.section == "year"))
        days = weekday_names()
        names = [days[(self.first_weekday + i) % 7] for i in range(7)]
        weekday = self.part_style("weekday")
        for column, name in enumerate(names):
            surface.draw_text(inset + 1 + 3 * column, inset + 1, name, weekday)
        today = datetime.date.today()
        calendar = self.calendar
        year, month, _ = calendar.from_date(day)
        first = calendar.to_fixed(year, month, 1)
        # Its place in the month, or the number a calendar that skips and doubles them (the
        # Tibetan) writes it with.
        labels = calendar.day_label if type(calendar).day_label is not CalendarSystem.day_label else None
        for row, week in enumerate(self.weeks()):
            for column, cell in enumerate(week):
                if cell is None:
                    continue
                style = self.part_style(
                    "day", selected=cell == day and self.section == "days", today=cell == today
                )
                number = labels(cell) if labels else cell.toordinal() - first + 1
                surface.draw_text(inset + 3 * column, inset + 2 + row, f"{number:>3}", style)
        spelled = self.spelled()
        if spelled:
            inner = self.width - 2 * inset
            x = inset + max(0, (inner - display_width(spelled)) // 2)
            surface.draw_text(x, inset + 2 + self.rows(), fit_cells(spelled, inner), self.part_style("title"))


class Calendar(CalendarView, DropDown):
    """A month of days, framed and modal, dropped by a :class:`DateButton`."""

    #: The view and the frame round it.
    WIDTH = CalendarView.WIDTH + 2
    HEIGHT = CalendarView.HEIGHT + 2
    #: With the row that spells the day.
    SPELLED_HEIGHT = CalendarView.SPELLED_HEIGHT + 2

    inset = 1

    def __init__(self, button: DateButton | None = None, day: datetime.date | None = None,
                 **kwargs: Any) -> None:
        super().__init__(day, **kwargs)
        #: The button that dropped this, and the line it fills.
        self.button = button

    def layout(self, width: int, height: int) -> None:
        """Keep the rectangle the button worked out; a cascade must not refit it."""

    def picked(self) -> None:
        self.choose()

    def choose(self) -> None:
        """The day goes into the line, and the calendar comes down."""
        self.close()
        if self.button is not None:
            self.button.pick(self.day)

    async def on_key(self, event: KeyEvent) -> bool:
        if event.matches("escape"):
            self.close()
        else:
            await super().on_key(event)
        # A modal calendar keeps every other key: nothing behind it may act.
        return True


class DateButton(History):
    """Three cells beside a date line, and the calendar they drop."""


    #: How the line spells a date: ``strftime``'s directives.
    date_format: str = reactive("%d-%m-%Y")

    def __init__(self, **kwargs: Any) -> None:
        take_declared(self, kwargs)
        super().__init__(**kwargs)

    def record(self) -> None:
        """A date line has no history to record into."""

    def parse(self, text: str) -> datetime.date | None:
        """The day *text* names in :attr:`date_format`, or None."""
        try:
            return datetime.datetime.strptime(text.strip(), self.date_format).date()
        except ValueError:
            return None

    def open(self) -> Calendar | None:
        """Drop the calendar on the line's day, or on today.  None if it cannot."""
        app, link = self.application, self.link
        if app is None or link is None or link.inert:
            return None
        popup = Calendar(self, self.parse(link.value))
        popup.date_format = self.date_format
        height = Calendar.SPELLED_HEIGHT
        x, y = self.popup_origin(Calendar.WIDTH, height)
        popup.pin_rect(x, y, Calendar.WIDTH, height)
        app.overlay(popup)
        return popup

    def step(self, text: str, index: int, delta: int) -> str | None:
        """*text* with its date stepped by *delta* at the place *index*.

        Today, if *text* is not a date yet; *text* unchanged if the step
        would leave the years a ``date`` can hold.  None for a place no
        directive covers, which leaves the line to step it as a number.
        """
        day = self.parse(text)
        if day is None:
            return datetime.date.today().strftime(self.date_format)
        for start, length, directive in spans(self.date_format):
            if start <= index < start + length:
                amount = delta * 10 ** (start + length - 1 - index)
                try:
                    if directive == "d":
                        day = day + datetime.timedelta(days=amount)
                    elif directive == "m":
                        day = add_months(day, amount)
                    elif directive in ("Y", "y"):
                        day = add_months(day, 12 * amount)
                    else:
                        return None
                except (OverflowError, ValueError):
                    return text
                if not 1 <= day.year <= 9999:
                    return text
                return day.strftime(self.date_format)
        return None

    def pick(self, day: datetime.date) -> None:
        """*day* into the line, in the line's own spelling."""
        self.choose(day.strftime(self.date_format))
