"""Translated text: English is the key, one TOML catalogue per language.

DOS Navigator fetched every caption through ``GetString(dlTopName)`` from one
resource set per language (``RESOURCE/ENGLISH``, ``RESOURCE/RUSSIAN``).  This
keeps the one-file-per-language shape and drops the numbered ids: the English
text is the key, so a caption is written once, where it is used, and a
language that lacks it shows the English instead::

    tr("Make directory")
    tr_n("{n} file", "{n} files", count)

A catalogue is ``<code>.toml`` in any directory registered here -- a layer's
``locales`` package, then the user's own -- and later registrations win, entry
by entry::

    [meta]
    name = "Latviešu"
    flag = "LV"
    direction = "ltr"   # or "rtl": the screen is mirrored (see is_rtl)

    [strings]
    "Make directory" = "Izveidot direktoriju"
    "~N~ame" = "~V~ārds"
    "{n} file" = ["{n} fails", "{n} faili", "{n} failu"]

**The hotkey belongs to the translator.**  A caption's ``~X~`` is part of the
string, so each language marks its own letter.

**Switching is live.**  :func:`tr` reads :data:`LOCALE`'s reactive ``code``, so
a binding or computed that calls it re-runs when the language changes -- which
is how a markup caption, emitted as ``_bind(lambda _o: _tr('...'))``, follows
Options without reopening anything.  Text formatted once and kept (a message
box, a status line built in a handler) is in the language of the moment it was
built.
"""

from __future__ import annotations

import re
import tomllib
from collections.abc import Callable, Iterable
from importlib.resources import files
from pathlib import Path
from typing import Any

import threading

from navkit.reactive import reactive, untracked

#: The language English text is written in; it needs no catalogue.
SOURCE = "en"


class Locale:
    """The one holder of the current language, so :func:`tr` can be followed."""

    #: A catalogue's file stem: ``"lv"``, ``"ru"``, ``"en"``.
    code: str = reactive(SOURCE)
    #: The same, as a plain attribute: what a worker thread reads, since the
    #: reactive graph's reader stack is the loop's alone.
    current: str = SOURCE

    def _reactive_changed(self, name: str) -> None:
        with untracked():
            self.current = self.code


#: The current language.  Assign ``LOCALE.code`` to switch.
LOCALE = Locale()

#: Where catalogues are looked for, in increasing precedence.
_SOURCES: list[Path | Any] = []
#: Merged ``{text: translation}`` per language, built on first use.
_CACHE: dict[str, dict[str, Any]] = {}
#: The same, keyed and valued without hotkey marks -- see :func:`tr_plain`.
_PLAIN: dict[str, dict[str, str]] = {}
#: Whether each language reads right to left, as its ``[meta]`` says.
_RTL: dict[str, bool] = {}
#: A right-to-left language's templates with each placeholder isolated -- see
#: :func:`isolated` -- by language and template.
_ISOLATED: dict[str, dict[str, str]] = {}
#: A ``str.format`` placeholder, ``{path}`` or ``{n:,}`` or ``{}``; not an
#: escaped ``{{`` or ``}}``.
_PLACEHOLDER = re.compile(r"(?<!\{)\{[^{}]*\}(?!\})")
#: FIRST STRONG ISOLATE and POP DIRECTIONAL ISOLATE.
FSI, PDI = "\u2068", "\u2069"
#: Each catalogue file's ``[meta]`` table, by path: what listing the
#: languages needs, read without parsing the strings after it.
_META: dict[str, dict[str, Any]] = {}


def register_package(package: str, *, below: bool = False) -> None:
    """Look for catalogues in *package* (a ``locales`` package) as well.

    With *below*, under every place registered: its catalogues add what the
    others leave untranslated, and change nothing they translate -- an
    add-on's catalogue that says a shared caption (``Re-read``) its own way
    must not reword the application's menus, nor overrule the user's own
    catalogue."""
    _register(files(package), below=below)


def register_directory(path: Path) -> None:
    """Look for catalogues in *path* as well, ahead of every package."""
    _register(Path(path))


def _register(source: Any, *, below: bool = False) -> None:
    if source not in _SOURCES:
        if below:
            _SOURCES.insert(0, source)
        else:
            _SOURCES.append(source)
    _CACHE.clear()
    _PLAIN.clear()
    _RTL.clear()
    _ISOLATED.clear()
    _META.clear()


def _files(code: str) -> Iterable[Any]:
    for source in _SOURCES:
        candidate = source.joinpath(f"{code}.toml")
        if candidate.is_file():
            yield candidate


def _read(candidate: Any) -> dict[str, Any]:
    """One catalogue, or nothing when it does not parse: English stands in."""
    try:
        return tomllib.loads(candidate.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError):
        return {}


#: The first table header after ``[meta]``: where a catalogue's head ends.
_BODY = re.compile(r"^\[(?!meta\])", re.MULTILINE)


def _meta(candidate: Any) -> dict[str, Any]:
    """A catalogue's ``[meta]`` table, parsing only the text before the next
    table -- a catalogue is hundreds of kilobytes of strings, and listing the
    languages (or asking which way one reads) needs none of them.  A head
    that does not parse alone falls back to reading the whole file."""
    key = str(candidate)
    found = _META.get(key)
    if found is None:
        try:
            text = candidate.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            text = ""
        body = _BODY.search(text)
        try:
            head = tomllib.loads(text[: body.start()] if body else text)
        except tomllib.TOMLDecodeError:
            head = _read(candidate)
        found = head.get("meta", {})
        if not isinstance(found, dict):
            found = {}
        _META[key] = found
    return found


def has_catalogue(code: str) -> bool:
    """Whether a catalogue for *code* exists anywhere registered (English always does)."""
    return code == SOURCE or any(True for _ in _files(code))


def catalogue(code: str) -> dict[str, Any]:
    """Every translation for *code*, merged across the registered places."""
    found = _CACHE.get(code)
    if found is None:
        found = {}
        if code != SOURCE:
            for candidate in _files(code):
                strings = _read(candidate).get("strings", {})
                found.update(
                    (key, value) for key, value in strings.items()
                    if not _unfinished(value)
                )
        _CACHE[code] = found
    return found


def _unfinished(value: Any) -> bool:
    """An entry ``tools/i18n.py extract`` left to be filled: ``""``, or forms all blank.

    A plural is extracted as ``["", "", ""]``, one blank per form, and kept
    it would translate every count to nothing rather than to English.
    """
    if isinstance(value, list):
        return not any(value)
    return value == ""


def languages() -> dict[str, str]:
    """``{code: name}`` for every language a catalogue exists for, English first."""
    names = {SOURCE: "English"}
    for source in _SOURCES:
        try:
            entries = list(source.iterdir())
        except OSError:
            continue
        for entry in sorted(entries, key=lambda e: e.name):
            if entry.name.endswith(".toml") and entry.is_file():
                code = entry.name.removesuffix(".toml")
                meta = _meta(entry)
                names[code] = meta.get("name") or names.get(code) or code
    return names


def flags() -> dict[str, str]:
    """``{code: region}`` for every catalogue whose ``[meta]`` names a flag.

    A language is not a country, so the catalogue says which flag stands for
    it; English, built in, takes Great Britain's.
    """
    found = {SOURCE: "GB"}
    for source in _SOURCES:
        try:
            entries = list(source.iterdir())
        except OSError:
            continue
        for entry in entries:
            if entry.name.endswith(".toml") and entry.is_file():
                region = _meta(entry).get("flag")
                if isinstance(region, str) and flag_emoji(region):
                    found[entry.name.removesuffix(".toml")] = region.upper()
    return found


def is_rtl(code: str | None = None) -> bool:
    """Whether *code* (the current language when None) reads right to left.

    Its catalogue says so, ``direction = "rtl"`` in ``[meta]``, the last
    registered place that says anything winning.  Read on every frame, so
    remembered per language until a place is registered.
    """
    code = _code() if code is None else code
    found = _RTL.get(code)
    if found is None:
        found = False
        if code != SOURCE:
            for candidate in _files(code):
                direction = _meta(candidate).get("direction")
                if direction in ("rtl", "ltr"):
                    found = direction == "rtl"
        _RTL[code] = found
    return found


def flag_emoji(region: str) -> str:
    """The flag for a two-letter *region* (``"LV"`` → ``🇱🇻``), or ``""``."""
    region = region.upper()
    if len(region) != 2 or not all("A" <= letter <= "Z" for letter in region):
        return ""
    return "".join(chr(0x1F1E6 + ord(letter) - ord("A")) for letter in region)


def _code() -> str:
    """The current language, followed on the loop and merely read off it."""
    if threading.current_thread() is threading.main_thread():
        return LOCALE.code
    return LOCALE.current


def isolated(template: str, code: str | None = None) -> str:
    """*template* with each placeholder between FSI and PDI when *code* (the
    current language) reads right to left; else *template* itself.

    What is put into a sentence -- a path, a file name, a number -- then
    takes its own direction from its first strong letter, as Unicode advises
    for text inserted into text (UAX #9, *Isolates*), and cannot pull the
    words and punctuation round it into its own: ``/home/user/a.txt`` in a
    Hebrew sentence was shown ``home/user/a.txt/``, its leading slash taken
    for the sentence's.  Both marks are format characters, no cell wide
    (:func:`navkit.bidi.display_width`), and a caller that takes a template
    apart at ``{path}`` still finds it.
    """
    code = _code() if code is None else code
    if "{" not in template or not is_rtl(code):
        return template
    done = _ISOLATED.setdefault(code, {})
    found = done.get(template)
    if found is None:
        found = done[template] = _PLACEHOLDER.sub(lambda match: FSI + match.group(0) + PDI, template)
    return found


#: Between a context and its text in a catalogue key: ``"job|~B~ackground"``.
CONTEXT_SEPARATOR = "|"


def tr(text: str, context: str = "") -> str:
    """*text* in the current language, or *text* itself when none is known.

    *context* tells apart one English caption meaning two things -- the
    colour's *Background* and the button sending a job to the background --
    as gettext's ``msgctxt`` does: the catalogue's key is then
    ``"context|text"``, and English shows *text*.  A literal, like *text*,
    for ``tools/i18n.py`` to see.

    A right-to-left language's placeholders come back isolated (:func:`isolated`).
    Safe on a worker thread too, where it is simply not followed.
    """
    code = _code()
    found = catalogue(code).get(f"{context}{CONTEXT_SEPARATOR}{text}" if context else text)
    if isinstance(found, list):
        found = found[0] if found else None
    return isolated(found if isinstance(found, str) and found else text, code)


def tr_n(singular: str, plural: str, n: int, **values: Any) -> str:
    """The form for *n*, formatted with ``n`` and *values*.

    The catalogue's entry is keyed by *singular* and holds the language's
    forms in the order its rule numbers them; a single string serves for all.
    """
    code = _code()
    found = catalogue(code).get(singular)
    if isinstance(found, str):
        text = found
    elif isinstance(found, list) and found:
        text = found[min(plural_form(code, n), len(found) - 1)]
    else:
        text = ""
    if not text:
        # A form left blank among filled ones is English for that count.
        text = singular if n == 1 else plural
    return isolated(text, code).format(n=n, **values)


def tr_plain(text: str) -> str:
    """*text*'s translation looked up and returned without hotkey marks.

    What finds a menu entry by its caption: an anchor is written in English
    with no tildes (``"Make directory"``) while the key carries them.  Where
    a catalogue has both -- ``"~F~ile"`` the menu's and ``"File"`` another's
    -- the hotkeyed one is the menu's, so it wins: Japanese writes the first
    ``ファイル(~F~)`` and the second ``ファイル``, and only the first is the
    caption an anchor looks for.
    """
    code = _code()
    plain = _PLAIN.get(code)
    if plain is None:
        entries = [(key, value) for key, value in catalogue(code).items() if isinstance(value, str)]
        plain = {
            key.replace("~", ""): value.replace("~", "")
            for key, value in sorted(entries, key=lambda entry: "~" in entry[0])
        }
        _PLAIN[code] = plain
    bare = text.replace("~", "")
    return plain.get(bare, bare)


def verbatim(text: str) -> str:
    """*text* unchanged, and never a key: a caption that is a symbol rather
    than a word (``"X"``, ``"Aa"``).  Markup translates a caption literal of
    ``text``/``title``/...; a call is not a literal, so
    ``text: verbatim("X")`` is shown as written in every language.
    """
    return text


def tr_noop(text: str) -> str:
    """*text* unchanged, marked for ``tools/i18n.py`` as a key.

    For a table of captions kept in English and translated where it is shown
    (``tr(entry.title)``): the extractor sees only literal arguments, and this
    is how a table's literals become them.
    """
    return text


# -- plural rules ------------------------------------------------------------


def _english(n: int) -> int:
    return 0 if n == 1 else 1


def _latvian(n: int) -> int:
    # one (..1 but not ..11), other, zero (..0 and ..11-..19): "1 fails",
    # "2 faili", "10 failu".
    if n % 10 == 1 and n % 100 != 11:
        return 0
    if n == 0 or n % 10 == 0 or 11 <= n % 100 <= 19:
        return 2
    return 1


def _slavic(n: int) -> int:
    if n % 10 == 1 and n % 100 != 11:
        return 0
    if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14:
        return 1
    return 2


def _polish(n: int) -> int:
    # one, few (..2-..4 but not ..12-..14), many: "1 plik", "2 pliki",
    # "5 plików", "22 pliki".
    if n == 1:
        return 0
    if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14:
        return 1
    return 2


def _czech(n: int) -> int:
    # one, few (2-4), other: "1 soubor", "2 soubory", "5 souborů".
    if n == 1:
        return 0
    if 2 <= n <= 4:
        return 1
    return 2


def _french(n: int) -> int:
    # one (0 and 1), other: "0 fichier", "1 fichier", "2 fichiers"; Brazilian
    # Portuguese counts the same way.
    return 0 if n in (0, 1) else 1


def _romanian(n: int) -> int:
    # one, few (0 and ..02-..19), other: "1 fișier", "2 fișiere",
    # "20 de fișiere", "101 de fișiere".
    if n == 1:
        return 0
    if n == 0 or 2 <= n % 100 <= 19:
        return 1
    return 2


def _lithuanian(n: int) -> int:
    # one (..1 but not ..11), few (..2-..9 but not ..12-..19), other (..0
    # and ..11-..19): "1 failas", "2 failai", "10 failų".
    if 11 <= n % 100 <= 19:
        return 2
    if n % 10 == 1:
        return 0
    if n % 10 >= 2:
        return 1
    return 2


def _slovenian(n: int) -> int:
    # one (..01), two (..02), few (..03-..04), other: "1 datoteka",
    # "2 datoteki", "3 datoteke", "5 datotek".
    if n % 100 == 1:
        return 0
    if n % 100 == 2:
        return 1
    if n % 100 in (3, 4):
        return 2
    return 3


def _one_but_eleven(n: int) -> int:
    # one (..1 but not ..11), other: Icelandic's "1 skrá", "11 skrár",
    # "21 skrá", and Macedonian's whole numbers the same way.
    return 0 if n % 10 == 1 and n % 100 != 11 else 1


def _hebrew(n: int) -> int:
    # one, two, other: "קובץ אחד", "שני קבצים", "5 קבצים".
    if n == 1:
        return 0
    if n == 2:
        return 1
    return 2


def _arabic(n: int) -> int:
    # zero, one, two, few (..03-..10), many (..11-..99), other.
    if n in (0, 1, 2):
        return n
    if 3 <= n % 100 <= 10:
        return 3
    if 11 <= n % 100 <= 99:
        return 4
    return 5


def _single(n: int) -> int:
    return 0


#: The index into a catalogue's list of forms, per language.  A language not
#: named here counts like English.
PLURAL_RULES: dict[str, Callable[[int], int]] = {
    "en": _english,
    "lv": _latvian,
    # Latgalian: CLDR has no rule; it counts as Latvian does -- "1 fails",
    # "2 faili", "10 failu".
    "ltg": _latvian,
    "ru": _slavic,
    "uk": _slavic,
    "be": _slavic,
    # Croatian and Serbian: one, few, other -- the same split as Russian's
    # for whole numbers.
    "hr": _slavic,
    "sr": _slavic,
    "pl": _polish,
    "cs": _czech,
    "sk": _czech,
    "ro": _romanian,
    "lt": _lithuanian,
    "sl": _slovenian,
    "fr": _french,
    "pt": _french,
    # Hindi and Bengali: one (0 and 1), other, CLDR's -- "1 फ़ाइल", "2 फ़ाइलें".
    "hi": _french,
    "bn": _french,
    # Persian and Armenian: one (0 and 1), other, CLDR's.  Urdu, Azerbaijani,
    # Kazakh, Uzbek and Georgian count like English; all but Urdu write both
    # forms alike, a noun after a number staying singular, as in Turkish.
    "fa": _french,
    "hy": _french,
    # Icelandic and Macedonian: one for ..1 but not ..11, other.  Galician,
    # Catalan, Basque and Albanian count like English.
    "is": _one_but_eleven,
    "mk": _one_but_eleven,
    "he": _hebrew,
    "ar": _arabic,
    "ja": _single,
    "zh": _single,
    "ko": _single,
    # Indonesian, Malay, Vietnamese and Thai do not inflect a noun for its
    # number.  Filipino is left to count like English, writing both forms alike.
    "id": _single,
    "ms": _single,
    "vi": _single,
    "th": _single,
}


def plural_form(code: str, n: int) -> int:
    """Which of *code*'s forms *n* takes."""
    return PLURAL_RULES.get(code.split("_")[0], _english)(abs(n))
