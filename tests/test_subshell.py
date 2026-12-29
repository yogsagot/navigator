"""The shell behind the command line, on a real pty.

Like ``test_process.py`` these fork: the integration is a conversation with a
real shell's prompt hook, and nothing short of one says whether the rc file
it is handed says what it means.  Each shell that is installed is exercised;
one that is not is skipped rather than faked.
"""

from __future__ import annotations

import asyncio
import base64
import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest

from navkit.console import ConsoleScreen
from navigator.lib.system.subshell import MARK, Subshell
from navigator.widgets.shell.console.console import prompt_cells

SHELLS = [
    pytest.param(name, marks=pytest.mark.skipif(
        shutil.which(name) is None, reason=f"{name} is not installed"))
    for name in ("bash", "zsh", "sh")
]


@pytest.fixture(autouse=True)
def home(tmp_path_factory, monkeypatch) -> Path:
    """A home of our own, whose rc files set the prompt DOS Navigator drew.

    The hook keeps whatever prompt the user's rc sets, so without this every
    expectation below would be the prompt of whoever runs the suite.
    """
    home = tmp_path_factory.mktemp("home")
    # Debian's /etc/bash.bashrc prints a sudo hint to a home without it.
    (home / ".sudo_as_admin_successful").touch()
    rc(home, bash="PS1='$PWD>'", zsh="PS1='%/>'")
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.delenv("ZDOTDIR", raising=False)
    return home


def rc(home: Path, *, bash: str, zsh: str) -> None:
    (home / ".bashrc").write_text(bash + "\n")
    (home / ".zshrc").write_text(zsh + "\n")


def text(screen: ConsoleScreen) -> list[str]:
    return [line.rstrip() for line in screen.screen.display if line.strip()]


async def session(
    shell: str,
    commands: list[tuple[str, Path | None]],
    prompts: list[tuple[bytes, Path | None]] | None = None,
):
    """Run *commands* one after another and return the screen and what finished.

    Every prompt the shell prints is appended to *prompts*, if given.
    """
    # Wide: an sh prompt is the whole tmp_path, and a long one would wrap.
    screen = ConsoleScreen(400, 24)
    finished: list[tuple[int, Path | None]] = []
    done = asyncio.Event()

    def on_finished(status, cwd):
        finished.append((status, cwd))
        done.set()

    def on_prompt(data, cwd):
        if prompts is not None:
            prompts.append((data, cwd))

    subshell = Subshell(screen, shell=shutil.which(shell), on_finished=on_finished,
                        on_prompt=on_prompt)
    try:
        for command, cwd in commands:
            done.clear()
            subshell.run(command, cwd)
            await asyncio.wait_for(done.wait(), 10)
    finally:
        subshell.stop()
    return screen, finished, subshell


def run(coro):
    return asyncio.run(coro)


@pytest.mark.parametrize("shell", SHELLS)
def test_a_command_finishes_with_its_status_and_directory(shell, tmp_path):
    screen, finished, _ = run(session(shell, [("echo hi; false", tmp_path)]))
    assert finished == [(1, tmp_path)]
    # The prompt the shell printed and was held back, then its echo, then the
    # output -- DOS Navigator's `DosWrite(ActiveDir + '>' + S)`.
    assert text(screen) == [f"{tmp_path}>echo hi; false", "hi"]


@pytest.mark.parametrize("shell", SHELLS)
def test_a_cd_on_the_command_line_is_reported(shell, tmp_path):
    (tmp_path / "sub").mkdir()
    _, finished, _ = run(session(shell, [("cd sub", tmp_path)]))
    assert finished == [(0, tmp_path / "sub")]


@pytest.mark.parametrize("shell", SHELLS)
def test_the_panel_s_directory_reaches_the_shell_silently(shell, tmp_path):
    (tmp_path / "a").mkdir()
    (tmp_path / "b").mkdir()
    screen, finished, _ = run(session(shell, [
        ("pwd", tmp_path / "a"),
        ("pwd", tmp_path / "b"),   # a different directory: a silent cd first
    ]))
    assert [cwd for _, cwd in finished] == [tmp_path / "a", tmp_path / "b"]
    # Nothing of the cd is on the screen: not its echo, not a second prompt.
    assert text(screen) == [
        f"{tmp_path / 'a'}>pwd", str(tmp_path / "a"),
        f"{tmp_path / 'b'}>pwd", str(tmp_path / "b"),
    ]


@pytest.mark.parametrize("shell", SHELLS)
def test_a_line_with_a_tab_in_it_is_not_completed(shell, tmp_path):
    screen, finished, _ = run(session(shell, [("printf '%s|' a\tb", tmp_path)]))
    assert finished[0][0] == 0
    assert "a|b|" in text(screen)[-1]


def test_a_tab_reaches_readline_without_bracketed_paste_as_itself(home, tmp_path):
    # macOS's bash 3.2 has no bracketed paste: the line goes in unbracketed,
    # and a tab must not be taken for completion.
    if shutil.which("bash") is None:
        pytest.skip("bash is not installed")
    rc(home, bash="PS1='$PWD>'; bind 'set enable-bracketed-paste off' 2>/dev/null", zsh="")
    screen, finished, _ = run(session("bash", [("printf '%s|' a\tb", tmp_path)]))
    assert finished[0][0] == 0
    assert "a|b|" in text(screen)[-1]


@pytest.mark.parametrize("shell", SHELLS)
def test_a_line_editor_s_variables_are_not_inherited(shell, tmp_path, monkeypatch):
    # `nav` run from atuin's search with enter_accept inherits these from the
    # bind -x binding, and bash-preexec would then never fire preexec.
    monkeypatch.setenv("READLINE_POINT", "0")
    monkeypatch.setenv("COMP_POINT", "0")
    run(session(shell, [('echo "${READLINE_POINT-unset} ${COMP_POINT-unset}" >out', tmp_path)]))
    assert (tmp_path / "out").read_text() == "unset unset\n"


def test_a_shell_that_exits_finishes_the_command(tmp_path):
    # No prompt comes back, so the command is finished by the exit instead,
    # with the wait status -- and the next command starts another shell.
    _, finished, subshell = run(session("sh", [("exit 3", tmp_path)]))
    assert finished == [(3 << 8, tmp_path)]
    assert not subshell.is_running


def detached(finished: list) -> Subshell:
    """A subshell that never forks, listening for marks with the nonce ``n``."""
    subshell = Subshell(ConsoleScreen(40, 5),
                        on_finished=lambda s, c: finished.append((s, c)))
    subshell._marks = re.compile(
        rb"\x1b\]%d;n;([ABDH])(?:;([^\x07\x1b]*))?(?:\x07|\x1b\\)" % MARK
    )
    subshell._mark_start = b"\x1b]%d;n;" % MARK
    subshell.busy = True
    return subshell


def test_a_mark_split_across_two_reads_is_still_a_mark():
    finished = []
    subshell = detached(finished)
    screen = subshell.screen
    mark = b"\x1b]%d;n;D;0;/tmp\x07" % MARK
    subshell._on_output(b"out\r\n" + mark[:9])
    assert finished == []
    subshell._on_output(mark[9:])
    assert finished == [(0, Path("/tmp"))]
    assert text(screen) == ["out"]


def test_a_long_mark_split_over_many_reads_is_still_a_mark():
    # A history answer is one mark of a hundred kilobytes or so; it arrives
    # over many reads and must not be let go as output halfway.
    subshell = detached([])
    entries = [f"echo a fairly long command number {n} --flag=/some/path/{n}" for n in range(2000)]
    answers = []
    subshell._histories.append(answers.append)
    payload = base64.b64encode("\0".join(entries).encode())
    mark = b"\x1b]%d;n;H;%s\x07" % (MARK, payload)
    assert len(mark) > 100_000
    for start in range(0, len(mark), 4096):
        subshell._on_output(mark[start : start + 4096])
    assert answers == [entries]
    assert text(subshell.screen) == []


def test_another_program_s_unended_osc_is_not_held_back():
    subshell = detached([])
    subshell._on_output(b"\x1b]0;" + b"x" * 5000)
    assert subshell._tail == b""


def test_a_mark_with_the_wrong_nonce_is_only_output():
    finished = []
    subshell = detached(finished)
    subshell._on_output(b"\x1b]%d;forged;D;0;/tmp\x07" % MARK)
    assert finished == []
    assert subshell.busy


@pytest.mark.parametrize("shell", SHELLS)
def test_a_prefix_added_to_the_prompt_is_kept(shell, home, tmp_path):
    # What a venv's activate does: the PS1 it prefixes is the wrapped one.
    rc(home, bash="PS1='p> '", zsh="PS1='p> '")
    own = f"{tmp_path}>" if shell == "sh" else "p> "
    prompts = []
    screen, _, _ = run(session(
        shell, [('PS1="(venv) $PS1"', tmp_path), ("true", tmp_path)], prompts))
    assert "".join(char for char, _ in prompt_cells(prompts[-1][0])) == f"(venv) {own}"
    # Nothing of it is left in the output before the prompt.
    assert text(screen) == [f'{own}PS1="(venv) $PS1"', f"(venv) {own}true"]


@pytest.mark.parametrize("shell", SHELLS)
def test_a_prompt_put_back_loses_its_prefix(shell, home, tmp_path):
    # What deactivate does: the wrapped PS1 saved before the prefix comes back.
    rc(home, bash="PS1='p> '", zsh="PS1='p> '")
    own = f"{tmp_path}>" if shell == "sh" else "p> "
    prompts = []
    run(session(shell, [
        ("old=$PS1", tmp_path), ('PS1="(venv) $PS1"', tmp_path),
        ("PS1=$old", tmp_path), ("true", tmp_path),
    ], prompts))
    assert "".join(char for char, _ in prompt_cells(prompts[-1][0])) == own


HOOKED = [param for param in SHELLS if param.values[0] != "sh"]


def bash_lists_its_commands() -> bool:
    """Whether bash has ``bind -X`` (4.3 and later), through which the hook
    finds atuin's and fzf's keys: macOS's 3.2 has not, and keeps readline's."""
    if shutil.which("bash") is None:
        return False
    found = subprocess.run(["bash", "-c", "echo ${BASH_VERSINFO[0]} ${BASH_VERSINFO[1]}"],
                           capture_output=True, text=True).stdout.split()
    return tuple(map(int, found)) >= (4, 3)


needs_bind_x = pytest.mark.skipif(not bash_lists_its_commands(), reason="bash before 4.3 has no bind -X")


@pytest.mark.parametrize("shell", HOOKED)
def test_the_prompt_is_the_user_s_own(shell, home, tmp_path):
    rc(home, bash=r"PS1='[\w] \$ '", zsh="PS1='[%~] %# '")
    prompts = []
    screen, _, _ = run(session(shell, [("echo hi", tmp_path)], prompts))
    sign = "$" if shell == "bash" else "%"
    assert prompts and prompts[-1][1] == tmp_path
    assert "".join(char for char, _ in prompt_cells(prompts[-1][0])) == f"[{tmp_path}] {sign} "
    # The same prompt is what the console log shows before the command.
    assert text(screen)[0] == f"[{tmp_path}] {sign} echo hi"


@pytest.mark.parametrize("shell", HOOKED)
def test_the_prompt_keeps_its_colours(shell, home, tmp_path):
    rc(home, bash=r"PS1='\[\e[32m\]ok\[\e[0m\]> '", zsh="PS1=$'%{\\e[32m%}ok%{\\e[0m%}> '")
    prompts = []
    run(session(shell, [("true", tmp_path)], prompts))
    cells = prompt_cells(prompts[-1][0])
    assert "".join(char for char, _ in cells) == "ok> "
    assert [style.fg for _, style in cells] == [2, 2, None, None]




def test_a_prompt_a_prompt_command_rebuilds_is_followed(home, tmp_path):
    if shutil.which("bash") is None:
        pytest.skip("bash is not installed")
    rc(home, bash="n=0; PROMPT_COMMAND='n=$((n+1)); PS1=\"p$n> \"'", zsh="")
    prompts = []
    screen, _, _ = run(session("bash", [("true", tmp_path), ("true", tmp_path)], prompts))
    shown = ["".join(char for char, _ in prompt_cells(data)) for data, _ in prompts]
    # The prompt after the last command may still be on its way when the
    # session stops: a command finishes at the D mark, before the prompt.
    assert shown[:2] == ["p1> ", "p2> "]
    assert text(screen) == ["p1> true", "p2> true"]


def test_bash_preexec_s_installer_stays_the_last_prompt_command(home, tmp_path):
    # bash-preexec installs itself from the first prompt; anything run after
    # its installer there switches preexec off for the first command, which
    # atuin then never records.  This stands in for it: the installer notes
    # whether our prompt command has already run.
    if shutil.which("bash") is None:
        pytest.skip("bash is not installed")
    rc(home, bash=(
        "__bp_install_string=$'__bp_trap_string=x\\n__fake_install'\n"
        "__fake_install() { echo ${__nav_wrapped:+after} >~/installed; "
        "PROMPT_COMMAND=${PROMPT_COMMAND//$__bp_install_string/:}; }\n"
        "PROMPT_COMMAND=$'true\\n'\"$__bp_install_string\""
    ), zsh="")
    _, finished, _ = run(session("bash", [("false", tmp_path)]))
    assert (home / "installed").read_text() == "after\n"
    assert finished == [(1, tmp_path)]


def test_the_last_line_of_a_multi_line_prompt_is_the_one_typed_on():
    cells = prompt_cells(b"\x1b[34mfirst line\r\nsecond> ")
    assert "".join(char for char, _ in cells) == "second> "
    # Colour set on the line above is still in force.
    assert cells[0][1].fg == 4


@pytest.mark.parametrize("shell", SHELLS)
def test_sync_moves_an_idle_shell_and_reprompts_there(shell, tmp_path):
    (tmp_path / "b").mkdir()

    async def go():
        screen = ConsoleScreen(80, 24)
        prompts: list[tuple[bytes, Path | None]] = []
        arrived = asyncio.Event()

        def on_prompt(data, cwd):
            prompts.append((data, cwd))
            arrived.set()

        subshell = Subshell(screen, shell=shutil.which(shell), on_prompt=on_prompt)
        try:
            # Asked before the shell is up: it is sent at the first prompt.
            subshell.sync(tmp_path / "b")
            subshell.start(tmp_path)
            while not prompts or prompts[-1][1] != tmp_path / "b":
                arrived.clear()
                await asyncio.wait_for(arrived.wait(), 10)
        finally:
            subshell.stop()
        return screen, prompts

    screen, prompts = run(go())
    assert prompts[-1][1] == tmp_path / "b"
    assert subshell_cd_left_no_trace(screen)


def subshell_cd_left_no_trace(screen: ConsoleScreen) -> bool:
    return not any("cd --" in line for line in text(screen))


async def completion(shell: str, line: str, point: int, cwd: Path):
    """Start *shell* in *cwd*, ask it to complete, and return the answer and the screen."""
    screen = ConsoleScreen(80, 24)
    answer: list[tuple[int, list[str]]] = []
    ready, got = asyncio.Event(), asyncio.Event()
    subshell = Subshell(screen, shell=shutil.which(shell),
                        on_prompt=lambda data, where: ready.set())
    try:
        subshell.start(cwd)
        await asyncio.wait_for(ready.wait(), 10)
        # Cleared before asking: the prompt after the answer can arrive in
        # the same read as the answer itself.
        ready.clear()
        assert subshell.complete(line, point, cwd,
                                 lambda start, found: (answer.append((start, found)), got.set()))
        await asyncio.wait_for(got.wait(), 10)
        # And the shell is back at its prompt, ready for a command.
        await asyncio.wait_for(ready.wait(), 10)
    finally:
        subshell.stop()
    return answer[0], screen


@pytest.mark.parametrize("shell", HOOKED)
def test_the_first_word_completes_to_a_command(shell, tmp_path):
    (start, found), _ = run(completion(shell, "ech", 3, tmp_path))
    assert start == 0 and "echo" in found


@pytest.mark.parametrize("shell", HOOKED)
def test_a_later_word_completes_to_a_file_where_the_command_would_run(shell, tmp_path):
    (tmp_path / "subdir").mkdir()
    (tmp_path / "subway.txt").write_text("")
    (start, found), screen = run(completion(shell, "ls sub", 6, tmp_path))
    assert start == 3
    assert sorted(found) == ["subdir", "subway.txt"]
    # Asked silently: nothing of the query reached the console.
    assert not any("__nav_complete" in line for line in text(screen))


@pytest.mark.parametrize("shell", HOOKED)
@pytest.mark.parametrize("line", ["ls my\\ dir/", "ls 'my dir/"])
def test_a_word_with_a_blank_escaped_or_quoted_completes_whole(shell, line, tmp_path):
    # Split at the blank, it was ``dir/`` and nothing was found.
    (tmp_path / "my dir").mkdir()
    (tmp_path / "my dir" / "inner.txt").write_text("")
    (start, found), _ = run(completion(shell, line, len(line), tmp_path))
    assert start == 3 and found == ["my dir/inner.txt"]


@pytest.mark.parametrize("line, word", [
    ("ls my\\ dir/", (3, "my dir/", 1)), ("ls 'my dir/", (3, "my dir/", 1)), ("ls sub", (3, "sub", 1)),
    ("ls ", (3, "", 1)), ("ech", (0, "ech", 0)), ("", (0, "", 0)), ('cp a\\ b "c d/x', (8, "c d/x", 2)),
])
def test_the_word_at_the_caret_is_read_as_a_shell_reads_it(line, word):
    from navigator.lib.system.subshell import shell_word

    assert shell_word(line, len(line)) == word


def test_a_complete_function_is_asked_for_its_command(home, tmp_path):
    if shutil.which("bash") is None:
        pytest.skip("bash is not installed")
    rc(home, bash="PS1='$ '\n_greet() { COMPREPLY=($(compgen -W 'hello help' -- \"$2\")); }\n"
                  "complete -F _greet greet", zsh="")
    (start, found), _ = run(completion("bash", "greet he", 8, tmp_path))
    assert start == 6 and sorted(found) == ["hello", "help"]


def test_the_query_stays_out_of_the_history(home, tmp_path):
    if shutil.which("bash") is None:
        pytest.skip("bash is not installed")
    run(completion("bash", "ech", 3, tmp_path))
    history = home / ".bash_history"
    assert not history.exists() or "__nav_complete" not in history.read_text()


def test_sh_cannot_complete(tmp_path):
    async def go():
        subshell = Subshell(ConsoleScreen(80, 24), shell=shutil.which("sh"))
        try:
            subshell.start(tmp_path)
            return subshell.can_complete, subshell.complete("ech", 3, tmp_path, lambda *a: None)
        finally:
            subshell.stop()

    assert run(go()) == (False, False)


@pytest.mark.parametrize("shell", HOOKED)
def test_two_queries_in_a_row_are_each_answered_their_own(shell, tmp_path):
    # Typing sends the next query before the last is answered; each answer
    # has to reach the one that asked it, not the latest.
    (tmp_path / "navml").mkdir()
    (tmp_path / "navml" / "widgets").mkdir()

    async def go():
        screen = ConsoleScreen(80, 24)
        ready, answers = asyncio.Event(), {}
        subshell = Subshell(screen, shell=shutil.which(shell),
                            on_prompt=lambda data, where: ready.set())
        try:
            subshell.start(tmp_path)
            await asyncio.wait_for(ready.wait(), 10)
            both = asyncio.Event()

            def answer(name):
                def got(start, found):
                    answers[name] = found
                    if len(answers) == 2:
                        both.set()
                return got

            subshell.complete("ls navm", 7, tmp_path, answer("first"))
            subshell.complete("ls navml/", 9, tmp_path, answer("second"))
            await asyncio.wait_for(both.wait(), 10)
        finally:
            subshell.stop()
        return answers

    answers = run(go())
    assert answers == {"first": ["navml"], "second": ["navml/widgets"]}


async def started(shell: str, cwd: Path, **callbacks):
    """A subshell at its first prompt, and the event its prompts set."""
    ready = asyncio.Event()
    on_prompt = callbacks.pop("on_prompt", None)

    def prompted(data, where):
        ready.set()
        if on_prompt is not None:
            on_prompt(data, where)

    subshell = Subshell(ConsoleScreen(80, 24), shell=shutil.which(shell),
                        on_prompt=prompted, **callbacks)
    subshell.start(cwd)
    await asyncio.wait_for(ready.wait(), 10)
    return subshell, ready


@pytest.mark.parametrize("shell", HOOKED)
def test_the_history_is_the_shell_s_own_newest_first(shell, home, tmp_path):
    histfile = home / ("hist." + shell)
    histfile.write_text("echo first\necho second\n")
    rc(home, bash=f"PS1='$ '; HISTFILE={histfile}; history -r",
       zsh=f"PS1='$ '; HISTFILE={histfile}; fc -R")

    async def go():
        subshell, _ = await started(shell, tmp_path)
        got = asyncio.Event()
        entries = []
        try:
            assert subshell.history(lambda found: (entries.extend(found), got.set()))
            await asyncio.wait_for(got.wait(), 10)
        finally:
            subshell.stop()
        return entries

    entries = run(go())
    assert entries[:2] == ["echo second", "echo first"]


def test_silent_lines_stay_out_of_the_history_without_ignorespace(home, tmp_path):
    # bash-preexec strips ignorespace from HISTCONTROL at its first prompt, so
    # the silent cd and the history query itself would otherwise be listed.
    if shutil.which("bash") is None:
        pytest.skip("bash is not installed")
    rc(home, bash="PS1='$ '; PROMPT_COMMAND='HISTCONTROL=${HISTCONTROL//ignorespace}'", zsh="")
    (tmp_path / "sub").mkdir()

    async def go():
        done = asyncio.Event()
        subshell, _ = await started("bash", tmp_path, on_finished=lambda *_: done.set())
        got = asyncio.Event()
        entries = []
        try:
            subshell.run("echo typed", tmp_path / "sub")   # a silent cd first
            await asyncio.wait_for(done.wait(), 10)
            assert subshell.history(lambda found: (entries.extend(found), got.set()))
            await asyncio.wait_for(got.wait(), 10)
        finally:
            subshell.stop()
        return entries

    assert run(go()) == ["echo typed"]


@pytest.mark.parametrize("shell", HOOKED)
def test_no_atuin_binding_means_readline_s_keys(shell, tmp_path):
    async def go():
        subshell, _ = await started(shell, tmp_path)
        subshell.stop()
        return subshell.up_binding, subshell.search_binding

    assert run(go()) == (None, None)


def fake_atuin(home: Path) -> Path:
    """An ``atuin`` that draws on the terminal and chooses ``chosen command``.

    atuin's own shell integration swaps descriptors, so what it chooses is
    written to its standard error and what it draws to its standard output.
    """
    bin_dir = home / "bin"
    bin_dir.mkdir(exist_ok=True)
    atuin = bin_dir / "atuin"
    atuin.write_text('#!/bin/sh\necho "FAKE ATUIN $ATUIN_QUERY"\necho "chosen command" >&2\n')
    atuin.chmod(0o755)
    return bin_dir


@needs_bind_x
def test_an_atuin_up_binding_is_recognised_and_run(home, tmp_path, monkeypatch):
    if shutil.which("bash") is None:
        pytest.skip("bash is not installed")
    bin_dir = fake_atuin(home)
    monkeypatch.setenv("PATH", f"{bin_dir}:{os.environ['PATH']}")
    rc(home, bash="PS1='$ '\n__atuin_history() { :; }\n"
                  "bind -x '\"\\e[A\": __atuin_history --shell-up-key-binding'\n"
                  "bind -x '\"\\C-r\": __atuin_history'", zsh="")
    finished = []

    async def go():
        subshell, ready = await started("bash", tmp_path,
                                        on_finished=lambda *a: finished.append(a))
        chosen = []
        try:
            bindings = subshell.up_binding, subshell.search_binding
            ready.clear()
            assert subshell.search_history("ls", ["--shell-up-key-binding"], chosen.append)
            assert subshell.busy  # the search has the keys while it runs
            await asyncio.wait_for(ready.wait(), 10)
        finally:
            subshell.stop()
        return bindings, chosen, subshell

    bindings, chosen, subshell = run(go())
    assert bindings == ("atuin", "atuin")
    assert chosen == ["chosen command"]
    assert not subshell.busy and finished == []  # no command finished
    shown = text(subshell.screen)
    assert "FAKE ATUIN ls" in shown
    assert not any("__nav_atuin" in line for line in shown)


def fake_fzf(home: Path) -> Path:
    """An ``fzf`` and a ``zoxide`` on a ``PATH`` of their own.

    fzf keeps what it was given in ``fzf.input`` -- its standard input, then a
    line of its arguments and one of ``FZF_DEFAULT_OPTS`` -- draws ``FAKE
    FZF`` on the terminal and chooses ``$FAKE_FZF_CHOICE``, else the first line it read.
    zoxide's database is two directories, and what it is told to add goes to
    ``zoxide.log``.
    """
    bin_dir = home / "bin"
    bin_dir.mkdir(exist_ok=True)
    fzf = bin_dir / "fzf"
    fzf.write_text(
        '#!/bin/sh\n'
        f'log={home}/fzf.input\n'
        '[ -t 0 ] && : > "$log" || cat > "$log"\n'
        'printf "ARGS %s\\nOPTS %s\\n" "$*" "$FZF_DEFAULT_OPTS" >> "$log"\n'
        'echo "FAKE FZF" > /dev/tty\n'
        'if [ -n "${FAKE_FZF_CHOICE+set}" ]; then printf "%s\\n" "$FAKE_FZF_CHOICE"\n'
        'else head -n 1 "$log"; fi\n'
    )
    zoxide = bin_dir / "zoxide"
    zoxide.write_text(
        '#!/bin/sh\n'
        'if [ "$1" = query ]; then printf "/z/one\\n/z/two\\n"; exit; fi\n'
        f'echo "$@" >> {home}/zoxide.log\n'
    )
    for program in (fzf, zoxide):
        program.chmod(0o755)
    return bin_dir


@pytest.fixture
def fzf_path(home, monkeypatch) -> Path:
    bin_dir = fake_fzf(home)
    monkeypatch.setenv("PATH", f"{bin_dir}:{os.environ['PATH']}")
    return bin_dir


async def picked(shell: str, cwd: Path, kind: str, line: str = "", listing: Path | None = None,
                 before: str | None = None):
    """What :meth:`Subshell.pick` handed back, after running *before* if given."""
    done = asyncio.Event()
    subshell, ready = await started(shell, cwd, on_finished=lambda *_: done.set())
    chosen = []
    try:
        if before is not None:
            ready.clear()
            subshell.run(before, cwd)
            await asyncio.wait_for(done.wait(), 10)
            await asyncio.wait_for(ready.wait(), 10)  # and its prompt, after
        ready.clear()
        assert subshell.pick(kind, line, chosen.append, listing)
        assert subshell.busy
        await asyncio.wait_for(ready.wait(), 10)
    finally:
        subshell.stop()
    return subshell, chosen


@pytest.mark.parametrize("shell", [*(pytest.param(*each.values, marks=[*each.marks, needs_bind_x], id=each.id)
                                     if each.values[0] == "bash" else each for each in HOOKED)])
def test_fzf_s_key_bindings_are_recognised(shell, home, tmp_path, fzf_path):
    rc(home,
       bash="__fzf_history__() { :; }\n__fzf_cd__() { :; }\nfzf-file-widget() { :; }\n"
            "bind -x '\"\\C-r\": __fzf_history__'\n"
            "bind '\"\\ec\": \" \\C-b\\C-k \\C-u`__fzf_cd__`\\e\\C-e\\er\\C-m\"'\n"
            "bind -x '\"\\C-t\": fzf-file-widget'",
       zsh="fzf-history-widget() { :; }\nfzf-cd-widget() { :; }\nfzf-file-widget() { :; }\n"
           "zle -N fzf-history-widget\nzle -N fzf-cd-widget\nzle -N fzf-file-widget\n"
           "bindkey '^R' fzf-history-widget\nbindkey '\\ec' fzf-cd-widget\n"
           "bindkey '^T' fzf-file-widget")

    async def go():
        subshell, _ = await started(shell, tmp_path)
        subshell.stop()
        return subshell

    subshell = run(go())
    assert (subshell.up_binding, subshell.search_binding, subshell.cd_binding,
            subshell.file_binding) == (None, "fzf", "fzf", "fzf")
    assert subshell.has_fzf


@pytest.mark.parametrize("shell", HOOKED)
def test_no_fzf_means_no_pick(shell, tmp_path, monkeypatch):
    if shutil.which("fzf"):
        pytest.skip("fzf is installed")

    async def go():
        subshell, _ = await started(shell, tmp_path)
        try:
            return subshell.has_fzf, subshell.pick("history", "", lambda _: None)
        finally:
            subshell.stop()

    assert run(go()) == (False, False)


@pytest.mark.parametrize("shell", HOOKED)
def test_fzf_searches_navigator_s_history_then_the_shell_s(shell, home, tmp_path, fzf_path):
    listing = tmp_path / "commands"
    listing.write_text("nav command\necho typed\n")
    subshell, chosen = run(picked(shell, tmp_path, "history", "ech", listing, before="echo typed"))
    assert chosen == ["nav command"]
    log = (home / "fzf.input").read_text().splitlines()
    # Navigator's first, each once, and no line of the hook's among them.
    assert log[:2] == ["nav command", "echo typed"]
    assert not any("__nav" in line for line in log)
    assert "ARGS --query=ech" in log
    assert any(line.startswith("OPTS") and "--scheme=history" in line for line in log)
    shown = text(subshell.screen)
    assert "FAKE FZF" in shown
    assert not any("__nav_fzf" in line for line in shown)


@pytest.mark.parametrize("shell", HOOKED)
def test_fzf_jumps_to_zoxide_s_directories_then_navigator_s(shell, home, tmp_path, fzf_path,
                                                             monkeypatch):
    monkeypatch.setenv("FAKE_FZF_CHOICE", "/z/two")
    monkeypatch.setenv("FZF_ALT_C_OPTS", "--mine")
    listing = tmp_path / "directories"
    listing.write_text("/z/one\n/nav/dir\n")
    _, chosen = run(picked(shell, tmp_path, "directories", "", listing))
    assert chosen == ["/z/two"]
    log = (home / "fzf.input").read_text().splitlines()
    assert log[:3] == ["/z/one", "/z/two", "/nav/dir"]
    opts = next(line for line in log if line.startswith("OPTS"))
    assert opts.endswith("--mine") and "--scheme=path" in opts


@pytest.mark.parametrize("shell", HOOKED)
def test_a_cancelled_pick_hands_back_nothing(shell, tmp_path, fzf_path, monkeypatch):
    monkeypatch.setenv("FAKE_FZF_CHOICE", "")
    _, chosen = run(picked(shell, tmp_path, "cd"))
    assert chosen in ([""], ["\n"]) and not chosen[0].strip()


@pytest.mark.parametrize("shell", HOOKED)
@pytest.mark.parametrize("feeds", [True, False])
def test_feeding_zoxide_silences_its_own_hook(shell, feeds, home, tmp_path):
    log = home / "hooked"
    rc(home,
       bash=f"__zoxide_hook() {{ echo hook >> {log}; }}\nPROMPT_COMMAND=\"__zoxide_hook;$PROMPT_COMMAND\"",
       zsh=f"__zoxide_hook() {{ echo hook >> {log} }}\nprecmd_functions+=(__zoxide_hook)")
    (tmp_path / "sub").mkdir()

    async def go():
        done = asyncio.Event()
        subshell = Subshell(ConsoleScreen(80, 24), shell=shutil.which(shell),
                            on_finished=lambda *_: done.set())
        subshell.feeds_zoxide = lambda: feeds
        try:
            subshell.run("cd sub", tmp_path)
            await asyncio.wait_for(done.wait(), 10)
        finally:
            subshell.stop()

    run(go())
    assert log.exists() is not feeds


def test_a_parked_shell_s_output_is_kept_and_painted_when_it_is_back():
    """The user's shell while the console is root's: nothing it prints is
    painted until it is unparked, then all of it, in order -- at most
    _PARKED_LIMIT of it, the oldest reads dropped first."""
    from navigator.lib.system import subshell as module

    screen = ConsoleScreen(80, 24)
    shell = Subshell(screen)
    shell.park()
    shell._on_output(b"one ")
    shell._on_output(b"two")
    assert shell.parked and not text(screen)
    shell.unpark()
    assert not shell.parked and text(screen) == ["one two"]

    shell.park()
    shell._on_output(b"x" * module._PARKED_LIMIT)
    shell._on_output(b"kept")
    assert shell._parked == [b"kept"] and shell.parked_dropped == module._PARKED_LIMIT
    shell.unpark()
    assert shell.parked_dropped == 0
