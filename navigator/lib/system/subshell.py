"""The shell behind the command line: one, long-lived, and its prompt held back.

DOS Navigator ran each command line by quitting to its loader, which handed the
string to ``COMSPEC /C`` and restarted the file manager afterwards
(``RUNCMD.INC``'s ``ExecString``, ``DN.ASM``).  The current directory survived
the round trip because DOS kept it globally, so a ``cd`` typed on the command
line moved the panel the file manager came back to.  A POSIX process cannot
change its parent's directory, so the nearest thing that keeps that property is
a shell that outlives every command: the user's ``$SHELL``, on the console's
pty, with their own rc files loaded -- aliases, functions and variables
included -- and one hook added after them.

**The hook is how the shell talks back.**  Before every prompt it prints a
private OSC carrying the last command's status and the shell's ``$PWD``, and it
brackets the prompt itself between two more.  So Navigator learns

* *when a command finished*, which is when the panels come back;
* *where the shell is*, which is how a typed ``cd`` moves the active panel;
* *which bytes are the prompt*, which are **held back** rather than painted.
  The command line is the prompt the user types at; a second one sitting in the
  console would be a lie about where the keys go.  The held-back prompt is
  what the command line shows, and it is painted into the console only when
  a command is sent, immediately before the shell echoes it, so the console
  log reads ``user@host:~$ ls`` -- the shape of DOS Navigator's
  ``DosWrite(ActiveDir + '>' + S)``, with the user's own prompt in it.

**The prompt is the user's**, bracketed rather than replaced: the hook keeps
whatever ``PS1`` the rc files or a prompt command set, and puts the two marks
around it, so the shell does every expansion -- ``\\w``, colours, a git
segment -- exactly as it would in a plain terminal.  DOS Navigator ignored
``PROMPT`` and drew ``<dir>>``; that is the one departure, taken on purpose,
and it survives as the fallback for a shell with no prompt of its own and for
``sh``, which has no hook to bracket one with.

Each mark is ``ESC ] 6973 ; <nonce> ; <kind> [; <data>] BEL``.  The nonce is
random per shell, so a program that happens to print something mark-shaped --
a nested shell with the same rc, a ``cat`` of this file -- cannot forge a
finished command.  A mark with a foreign nonce is not a mark and goes to the
screen, where the emulator drops an OSC it does not know.

**The directory flows both ways.**  The shell tells Navigator where it is after
every command; Navigator tells the shell where the active panel is before one,
with a *silent* ``cd``: a leading space keeps it out of the history, and
everything the shell prints until its next prompt is swallowed.  Only when the
two differ, so an ordinary command costs no extra round trip.  The same ``cd``
is sent whenever the active panel moves while the shell is idle
(:meth:`Subshell.sync`), which is what keeps the prompt on the command line
naming the panel's directory.
"""

from __future__ import annotations

import base64
import binascii
import os
import re
import secrets
import shlex
import shutil
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable

from navkit.console import ConsoleScreen
from navkit.events import Event
from navkit.process import DEFAULT_TERM, AttachedPty, PtyProcess

from navigator.lib.system import fuzzy
from navigator.lib.system.tempdir import temp_root as _temp_root
from navigator.lib.system.which import which as _which

#: The OSC number the marks are carried under.  Private: no terminal assigns it.
MARK = 6973

#: How long one of our own marks may grow while it waits for its end.  A
#: history or completion answer is a single mark of base64 and can run to a
#: few hundred kilobytes, arriving over many reads.
_MARK_LIMIT = 4 * 1024 * 1024

#: Bracketed paste on and off, as the shell's line editor announces them.
_PASTE_ON = b"\x1b[?2004h"
_PASTE_OFF = b"\x1b[?2004l"

#: What bash sets only while a ``bind -x`` binding or a completion function
#: runs -- and exports to whatever is started from there, which is ``nav``
#: itself when atuin's search runs it with ``enter_accept``.  Inherited by the
#: shell, they tell bash-preexec that every command is a keybinding, so its
#: ``preexec`` never fires and atuin records nothing.
_LINE_EDITOR_VARIABLES = (
    "READLINE_LINE", "READLINE_POINT", "READLINE_MARK",
    "COMP_LINE", "COMP_POINT", "COMP_WORDS", "COMP_CWORD", "COMP_KEY", "COMP_TYPE",
)


@dataclass(frozen=True, slots=True)
class CommandFinished(Event):
    """The shell is back at its prompt after a command the command line sent.

    Posted to the application rather than called from the pty's reader, so
    whatever it changes -- the panels coming back, the focus, a panel's
    directory -- is dispatched and painted with a batch like any keystroke.
    """

    status: int
    cwd: Path | None


@dataclass(frozen=True, slots=True)
class HistoryReady(Event):
    """The shell's history, newest first, for Up on the idle console."""

    entries: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class HistoryChosen(Event):
    """What atuin's search handed back: empty if it was cancelled."""

    text: str


@dataclass(frozen=True, slots=True)
class PickChosen(Event):
    """What fzf handed back (:meth:`Subshell.pick`): a line a choice, empty if
    it was cancelled."""

    text: str


@dataclass(frozen=True, slots=True)
class CompletionsReady(Event):
    """The shell answered Tab: *candidates* for ``line[start:point]``.

    Posted, like :class:`CommandFinished`, so it is applied in a batch.  It
    carries the line and caret it was asked about, and is dropped if the
    command line has moved on since.
    """

    line: str
    point: int
    start: int
    candidates: tuple[str, ...]


#: Tab on the command line, answered by bash: the candidates for the word at the
#: caret, as readline would find them.  ``$1`` is the line in base64 and ``$2``
#: the caret; the answer is a ``C`` mark carrying where the word starts and the
#: candidates, NUL-separated and in base64, so nothing in them can end the mark.
#: Words are split on blanks, which is readline's split for everything but
#: quoted text.  The first word is a command -- ``compgen -c`` knows aliases,
#: functions and builtins as well as ``PATH`` -- and every later one goes to the
#: command's own completion: the ``complete`` spec, loaded on demand when
#: bash-completion is installed, and a ``-F`` function called the way readline
#: calls it.  Files are the fallback, as they are for readline.
_BASH_COMPLETE = r"""
__nav_complete() {
    local line point left cur cmd spec func
    line=$(printf '%s' "$1" | base64 -d 2>/dev/null) point=$2
    left=${line:0:point}
    local -a words reply=()
    local __nav_item
    read -ra words <<< "$left"
    [[ -z $left || $left =~ [[:space:]]$ ]] && words+=("")
    local cword=$(( ${#words[@]} - 1 ))
    cur=${words[cword]}
    if (( $# >= 4 )); then
        # The word at the caret as Navigator read it, its escapes and quotes
        # taken off, and where it falls: a blank in it is no word break.
        cur=$(printf '%s' "$3" | base64 -d 2>/dev/null) cword=$4
        words=("${words[@]:0:cword}" "$cur")
    fi
    if (( cword == 0 )) && [[ $cur != */* ]]; then
        reply=(); while IFS= read -r __nav_item; do reply+=("$__nav_item"); done < <(compgen -c -- "$cur" 2>/dev/null | sort -u)
    else
        cmd=${words[0]}
        spec=$(complete -p -- "$cmd" 2>/dev/null)
        if [[ -z $spec ]]; then
            if declare -F _comp_load >/dev/null; then
                _comp_load -- "$cmd" >/dev/null 2>&1
            elif declare -F _completion_loader >/dev/null; then
                _completion_loader "$cmd" >/dev/null 2>&1
            fi
            spec=$(complete -p -- "$cmd" 2>/dev/null)
        fi
        if [[ $spec =~ \ -F\ ([^ ]+) ]]; then
            func=${BASH_REMATCH[1]}
            local COMP_LINE=$left COMP_POINT=${#left} COMP_CWORD=$cword
            local COMP_KEY=9 COMP_TYPE=9
            local -a COMP_WORDS=("${words[@]}") COMPREPLY=()
            "$func" "$cmd" "$cur" "${words[cword-1]}" >/dev/null 2>&1
            reply=("${COMPREPLY[@]}")
        elif [[ -n $spec ]]; then
            spec=${spec#complete }
            spec=${spec% *}
            reply=(); while IFS= read -r __nav_item; do reply+=("$__nav_item"); done < <(eval "compgen $spec -- \"\$cur\"" 2>/dev/null)
        fi
        if (( ${#reply[@]} == 0 )) && [[ -z $spec || $spec == *default* ]]; then
            reply=(); while IFS= read -r __nav_item; do reply+=("$__nav_item"); done < <(compgen -f -- "$cur" 2>/dev/null)
        fi
    fi
    printf '@MARK@;C;%s;%s\007' "$(( ${#left} - ${#cur} ))" \
        "$( (( ${#reply[@]} )) && printf '%s\0' "${reply[@]}" | base64 | tr -d '\n')"
}
"""

#: The same for zsh, which cannot be asked what its own completion system
#: would offer -- compsys runs only inside the line editor, on a line it is
#: editing -- so this is the two things the shell *can* be asked: which
#: commands it knows, and which files a word names.
_ZSH_COMPLETE = r"""
__nav_complete() {
    local line=$(print -rn -- $1 | base64 -d 2>/dev/null) point=$2
    local left=${line[1,point]}
    local -a words reply
    words=(${=left})
    [[ -z $left || $left == *[[:space:]] ]] && words+=('')
    local cur=${words[-1]}
    if (( $# >= 4 )); then
        # The word at the caret as Navigator read it (see bash's).
        cur=$(print -rn -- $3 | base64 -d 2>/dev/null)
        words=(${words[1,$4]} $cur)
    fi
    local pat=${(b)cur}
    if (( ${#words} == 1 )) && [[ $cur != */* ]]; then
        reply=(${(M)${(k)aliases}:#${~pat}*} ${(M)${(k)functions}:#${~pat}*}
               ${(M)${(k)builtins}:#${~pat}*} ${(M)${(k)commands}:#${~pat}*})
        reply=(${(u)reply})
    else
        [[ $cur == '~'* ]] && pat="~${(b)cur[2,-1]}"
        reply=(${~pat}*(N))
    fi
    printf '@MARK@;C;%s;%s\a' "$(( ${#left} - ${#cur} ))" \
        "$( (( ${#reply} )) && print -rn -- ${(pj:\0:)reply} | base64 | tr -d '\n')"
}
"""

#: Up on the idle console, answered by bash.  ``__nav_history`` is the shell's
#: own history, newest first, as an ``H`` mark -- what readline's Up walks.
#: ``__nav_atuin`` is what atuin's Up and Ctrl+R bindings run, run the same
#: way: its interface on the terminal, the chosen command on the swapped
#: descriptor, handed back as an ``R`` mark.  The ``O`` mark before it is where
#: the console starts showing, so the line that ran it is never seen.
#: ``__nav_keys`` says, once, which of the two the user's Up and Ctrl+R are,
#: from ``bind -X``: bash 5.3 prints its bindings ``"\e[A" "command"``, without
#: the colon earlier ones put after the key.  ``__nav_forget`` drops the line just run if it began with a space, which
#: ``ignorespace`` would have kept out -- but bash-preexec strips that from
#: ``HISTCONTROL``, because it reads the command from ``history 1``, so every
#: silent line would be in the history.  Dropped at the next prompt, first,
#: it is gone before a prompt command's ``history -a`` writes it out and after
#: preexec has read it.
_BASH_HISTORY = r"""
__nav_forget() {
    local re='^ *([0-9]+)[ *]  ' last
    last=$(HISTTIMEFORMAT= builtin history 1)
    [[ $last =~ $re ]] && builtin history -d "${BASH_REMATCH[1]}"
    return "${__nav_status:-0}"
}
__nav_history() {
    __nav_forget
    local -a entries
    local __nav_item
    # history N, not fc -l -N: bash 3.2's fc refuses a range longer than the
    # history (macOS's, at first) where later ones list what there is.  Each
    # line is "%5d%c %s" -- the number, * if edited, a blank -- oldest first.
    # Newest first, reversed by awk (tac is GNU's, tail -r BSD's).
    entries=(); while IFS= read -r __nav_item; do entries+=("$__nav_item"); done < <(
        HISTTIMEFORMAT= builtin history 1000 2>/dev/null | sed -e 's/^ *[0-9][0-9]*[* ] //' -e 's/^[[:space:]]*//' |
        awk '{ line[NR] = $0 } END { for (i = NR; i > 0; i--) print line[i] }')
    printf '@MARK@;H;%s\007' \
        "$( (( ${#entries[@]} )) && printf '%s\0' "${entries[@]}" | base64 | tr -d '\n')"
}
__nav_atuin() {
    local line out
    line=$(printf '%s' "$1" | base64 -d 2>/dev/null)
    shift
    printf '@MARK@;O\007'
    out=$(ATUIN_SHELL_BASH=t ATUIN_LOG=error ATUIN_QUERY="$line" atuin search "$@" -i 3>&1 1>&2 2>&3)
    printf '@MARK@;R;%s\007' "$(printf '%s' "$out" | base64 | tr -d '\n')"
}
__nav_keys() {
    local keys line up= search= cd= file=
    keys=$(bind -X 2>/dev/null)
    keys=${keys//'": "'/'" "'}
    [[ $keys == *'"\e[A" "__atuin_history'* ]] && up=atuin
    [[ $keys == *'"\C-r" "__atuin_history'* ]] && search=atuin
    # fzf's bindings are bind -x in one version and macros in another.
    while IFS= read -r line; do
        case $line in
            '"\C-r"'*__fzf_history__*) search=fzf ;;
            '"\ec"'*__fzf_cd__*) cd=fzf ;;
            '"\C-t"'*fzf-file-widget*|'"\C-t"'*__fzf_select__*) file=fzf ;;
        esac
    done <<< "$(bind -X 2>/dev/null; bind -s 2>/dev/null)"
    printf '@MARK@;U;%s;%s;%s;%s;%s;%s\007' "$up" "$search" "$cd" "$file" \
        "$(command -v fzf)" "$(command -v zoxide)"
}
__nav_keys
"""

#: The same three for zsh, whose history is ``fc`` too and whose atuin
#: bindings are ZLE widgets -- so they are recognised by name and atuin is run
#: directly, the way its own widget runs it.
_ZSH_HISTORY = r"""
__nav_history() {
    local -a entries
    entries=("${(@f)$(fc -lnr -1000 2>/dev/null)}")
    printf '@MARK@;H;%s\a' \
        "$( (( ${#entries} )) && print -rn -- ${(pj:\0:)entries} | base64 | tr -d '\n')"
}
__nav_atuin() {
    local line=$(print -rn -- $1 | base64 -d 2>/dev/null) out
    shift
    printf '@MARK@;O\a'
    out=$(ATUIN_SHELL_ZSH=t ATUIN_LOG=error ATUIN_QUERY=$line atuin search "$@" -i 3>&1 1>&2 2>&3)
    printf '@MARK@;R;%s\a' "$(print -rn -- $out | base64 | tr -d '\n')"
}
__nav_keys() {
    local up= search= cd= file=
    [[ $(bindkey '^[[A') == *atuin* || $(bindkey '^[OA') == *atuin* ]] && up=atuin
    [[ $(bindkey '^R') == *atuin* ]] && search=atuin
    [[ $(bindkey '^R') == *fzf-history-widget* ]] && search=fzf
    [[ $(bindkey '\ec') == *fzf-cd-widget* ]] && cd=fzf
    [[ $(bindkey '^T') == *fzf-file-widget* ]] && file=fzf
    printf '@MARK@;U;%s;%s;%s;%s;%s;%s\a' "$up" "$search" "$cd" "$file" \
        "${commands[fzf]-}" "${commands[zoxide]-}"
}
__nav_keys
"""


#: fzf on the console, for :meth:`Subshell.pick` (a departure: DOS Navigator
#: had no fuzzy finder).  ``__nav_fzf KIND QUERY [FILE]`` -- *QUERY* in
#: base64, *FILE* Navigator's own list, put first -- runs fzf over what *KIND*
#: names, the way fzf's own key bindings run it, the user's ``FZF_*_OPTS``
#: last so they win: ``history`` (Ctrl+R: the file, then the shell's
#: history), ``directories`` (zoxide's database by frecency, then the file),
#: ``cd`` (Alt+C: the directories below, ``FZF_ALT_C_COMMAND``'s if set) and
#: ``files`` (Ctrl+T, several).  fzf draws on the terminal itself, so its
#: choice is plainly its output, handed back as an ``R`` mark after the ``O``
#: mark that starts the console showing.
_BASH_FZF = r"""
__nav_fzf() {
    local kind=$1 query file=${3-} out
    query=$(printf '%s' "$2" | base64 -d 2>/dev/null)
    __nav_forget
    printf '@MARK@;O\007'
    case $kind in
    history)
        out=$({ [[ -n $file ]] && cat -- "$file"
                HISTTIMEFORMAT= fc -lnr -100000 2>/dev/null | sed 's/^[[:space:]]*//'; } |
              awk 'NF && !/^ *__nav_/ && !s[$0]++' |
              FZF_DEFAULT_OPTS="${FZF_DEFAULT_OPTS-} --scheme=history +m ${FZF_CTRL_R_OPTS-}" \
              fzf --query="$query") ;;
    directories)
        out=$({ command -v zoxide >/dev/null && zoxide query -l 2>/dev/null
                [[ -n $file ]] && cat -- "$file"; } |
              awk 'NF && !/^ *__nav_/ && !s[$0]++' |
              FZF_DEFAULT_OPTS="${FZF_DEFAULT_OPTS-} --scheme=path +m ${FZF_ALT_C_OPTS-}" \
              fzf --query="$query") ;;
    cd)
        if [[ -n ${FZF_ALT_C_COMMAND-} ]]; then
            out=$(eval "$FZF_ALT_C_COMMAND" |
                  FZF_DEFAULT_OPTS="${FZF_DEFAULT_OPTS-} --scheme=path +m ${FZF_ALT_C_OPTS-}" \
                  fzf --query="$query")
        else
            out=$(FZF_DEFAULT_OPTS="${FZF_DEFAULT_OPTS-} --scheme=path +m ${FZF_ALT_C_OPTS-}" \
                  fzf --walker=dir,follow,hidden --query="$query")
        fi ;;
    files)
        if [[ -n ${FZF_CTRL_T_COMMAND-} ]]; then
            out=$(eval "$FZF_CTRL_T_COMMAND" |
                  FZF_DEFAULT_OPTS="${FZF_DEFAULT_OPTS-} --scheme=path -m ${FZF_CTRL_T_OPTS-}" \
                  fzf --query="$query")
        else
            out=$(FZF_DEFAULT_OPTS="${FZF_DEFAULT_OPTS-} --scheme=path -m ${FZF_CTRL_T_OPTS-}" \
                  fzf --walker=file,dir,follow,hidden --query="$query")
        fi ;;
    esac
    printf '@MARK@;R;%s\007' "$(printf '%s' "$out" | base64 | tr -d '\n')"
}
"""

#: The same for zsh.  ``fc -lnr 1`` is the whole history: zsh refuses an
#: event before its first where bash takes the oldest it has.
_ZSH_FZF = r"""
__nav_fzf() {
    local kind=$1 query=$(print -rn -- $2 | base64 -d 2>/dev/null) file=${3-} out
    printf '@MARK@;O\a'
    case $kind in
    history)
        out=$({ [[ -n $file ]] && cat -- $file; fc -lnr 1 2>/dev/null; } |
              awk 'NF && !/^ *__nav_/ && !s[$0]++' |
              FZF_DEFAULT_OPTS="${FZF_DEFAULT_OPTS-} --scheme=history +m ${FZF_CTRL_R_OPTS-}" \
              fzf --query=$query) ;;
    directories)
        out=$({ (( $+commands[zoxide] )) && zoxide query -l 2>/dev/null
                [[ -n $file ]] && cat -- $file; } |
              awk 'NF && !/^ *__nav_/ && !s[$0]++' |
              FZF_DEFAULT_OPTS="${FZF_DEFAULT_OPTS-} --scheme=path +m ${FZF_ALT_C_OPTS-}" \
              fzf --query=$query) ;;
    cd)
        if [[ -n ${FZF_ALT_C_COMMAND-} ]]; then
            out=$(eval "$FZF_ALT_C_COMMAND" |
                  FZF_DEFAULT_OPTS="${FZF_DEFAULT_OPTS-} --scheme=path +m ${FZF_ALT_C_OPTS-}" \
                  fzf --query=$query)
        else
            out=$(FZF_DEFAULT_OPTS="${FZF_DEFAULT_OPTS-} --scheme=path +m ${FZF_ALT_C_OPTS-}" \
                  fzf --walker=dir,follow,hidden --query=$query)
        fi ;;
    files)
        if [[ -n ${FZF_CTRL_T_COMMAND-} ]]; then
            out=$(eval "$FZF_CTRL_T_COMMAND" |
                  FZF_DEFAULT_OPTS="${FZF_DEFAULT_OPTS-} --scheme=path -m ${FZF_CTRL_T_OPTS-}" \
                  fzf --query=$query)
        else
            out=$(FZF_DEFAULT_OPTS="${FZF_DEFAULT_OPTS-} --scheme=path -m ${FZF_CTRL_T_OPTS-}" \
                  fzf --walker=file,dir,follow,hidden --query=$query)
        fi ;;
    esac
    printf '@MARK@;R;%s\a' "$(print -rn -- $out | base64 | tr -d '\n')"
}
"""

#: Interface's *Feed zoxide*: the panels tell zoxide every directory they
#: come to, and one the shell ``cd``\ s to the active panel follows -- so
#: zoxide's own hook, were it left, would count those twice.  It is made to
#: do nothing, keeping the status it was called with.
_BASH_ZOXIDE = r"""
declare -F __zoxide_hook >/dev/null && __zoxide_hook() { return "$?"; }
"""
_ZSH_ZOXIDE = r"""
(( $+functions[__zoxide_hook] )) && __zoxide_hook() { return $? }
"""


def _bash_rc(nonce: str, feeds_zoxide: bool = False) -> str:
    # $? is caught first and the mark printed last, so a prompt command the
    # user's rc installed -- starship, a git prompt -- neither clobbers the
    # status nor rewrites PS1 after us.  PROMPT_COMMAND may be an array in
    # bash 5.1 and later, and appending to an array's first element would put
    # the other elements after the mark.
    mark = f"\\033]{MARK};{nonce}"
    return f"""\
[ -r /etc/bash.bashrc ] && . /etc/bash.bashrc
[ -r ~/.bashrc ] && . ~/.bashrc
__nav_prompt() {{
    local p=${{PWD//\\\\/\\\\\\\\}}
    p=${{p//\\$/\\\\\\$}}
    p=${{p//\\`/\\\\\\`}}
    printf '{mark};D;%s;%s\\007' "$__nav_status" "$PWD"
    # The user's own prompt, bracketed rather than replaced: whatever set it
    # -- the rc, or a prompt command that rebuilds it every time -- left
    # something other than what we set last, and that is the one to keep.
    # It may be built on ours -- a venv's activate prefixes "(venv) ", its
    # deactivate puts back an older one -- so our marks come out of it first.
    local a="\\[{mark};A\\007\\]" b="\\[{mark};B\\007\\]"
    if [[ $PS1 != "$__nav_wrapped" ]]; then
        __nav_ps1=${{PS1//"$a"/}}
        __nav_ps1=${{__nav_ps1//"$b"/}}
    fi
    local own=${{__nav_ps1:-$p>}}
    __nav_wrapped="$a$own$b"
    PS1=$__nav_wrapped
    PS2=''
}}
if [[ "$(declare -p PROMPT_COMMAND 2>/dev/null)" == "declare -a"* ]]; then
    PROMPT_COMMAND=('__nav_status=$?;__nav_forget' "${{PROMPT_COMMAND[@]}}" __nav_prompt)
else
    # bash-preexec installs itself from the first prompt, and anything run
    # after its installer in that prompt takes preexec's place, so the first
    # command would never reach preexec -- or atuin.  It is kept last.
    __nav_bp=
    if [[ -n ${{__bp_install_string-}} && $PROMPT_COMMAND == *"$__bp_install_string"* ]]; then
        __nav_bp=$__bp_install_string
        PROMPT_COMMAND=${{PROMPT_COMMAND//"$__bp_install_string"/}}
        PROMPT_COMMAND=${{PROMPT_COMMAND%$'\\n'}}
    fi
    # zoxide's init leaves "__zoxide_hook;" in an empty one, and a ";" after
    # that would be ";;", a syntax error that ends every prompt.
    while [[ $PROMPT_COMMAND == *[\\;[:space:]] ]]; do PROMPT_COMMAND=${{PROMPT_COMMAND%?}}; done
    PROMPT_COMMAND="__nav_status=\\$?;__nav_forget;${{PROMPT_COMMAND:+$PROMPT_COMMAND;}}__nav_prompt${{__nav_bp:+$'\\n'$__nav_bp}}"
    unset __nav_bp
fi
HISTCONTROL="ignorespace${{HISTCONTROL:+:$HISTCONTROL}}"
""" + (_BASH_COMPLETE + _BASH_HISTORY + _BASH_FZF
       + (_BASH_ZOXIDE if feeds_zoxide else "")).replace("@MARK@", mark)


def _zsh_env() -> str:
    # zsh reads every startup file from $ZDOTDIR, so it is pointed here and
    # each of these reads the user's own from where it really is.
    return """\
__nav_zdotdir=$ZDOTDIR
ZDOTDIR=${NAV_USER_ZDOTDIR:-$HOME}
[[ -r $ZDOTDIR/.zshenv ]] && source $ZDOTDIR/.zshenv
NAV_USER_ZDOTDIR=$ZDOTDIR
ZDOTDIR=$__nav_zdotdir
"""


def _zsh_rc(nonce: str, feeds_zoxide: bool = False) -> str:
    mark = f"\\e]{MARK};{nonce}"
    return f"""\
ZDOTDIR=$NAV_USER_ZDOTDIR
unset NAV_USER_ZDOTDIR __nav_zdotdir
[[ -r $ZDOTDIR/.zshrc ]] && source $ZDOTDIR/.zshrc
[[ $ZDOTDIR == $HOME ]] && unset ZDOTDIR
__nav_status() {{ __nav_s=$? }}
__nav_prompt() {{
    printf '{mark};D;%s;%s\\a' "$__nav_s" "$PWD"
    local a=$'%{{{mark};A\\a%}}' b=$'%{{{mark};B\\a%}}'
    if [[ $PS1 != "$__nav_wrapped" ]]; then
        __nav_ps1=${{PS1//"$a"/}}
        __nav_ps1=${{__nav_ps1//"$b"/}}
    fi
    __nav_wrapped=$a${{__nav_ps1:-%/>}}$b
    PS1=$__nav_wrapped
    PS2='' RPS1='' RPROMPT=''
}}
precmd_functions=(__nav_status $precmd_functions __nav_prompt)
setopt HIST_IGNORE_SPACE
""" + (_ZSH_COMPLETE + _ZSH_HISTORY + _ZSH_FZF
       + (_ZSH_ZOXIDE if feeds_zoxide else "")).replace("@MARK@", mark)


def _sh_rc(nonce: str) -> str:
    # No prompt hook in a POSIX shell, so PS1 is the hook: dash and busybox
    # ash expand a command substitution in it before writing any of it, and
    # one that writes the D and A marks to stderr -- where the prompt goes --
    # puts them ahead of the prompt.  Whatever is put in front of our PS1 --
    # a venv's activate prefixes "(venv) " -- then lands inside the prompt
    # rather than in the output before it.
    esc, bel = "\033", "\007"
    mark = f"\\033]{MARK};{nonce}"
    return (
        f"__nav_marks() {{ printf '{mark};D;%s;%s\\007{mark};A\\007' \"$1\" \"$PWD\" >&2; }}\n"
        f"PS1='$(__nav_marks $?)$PWD>{esc}]{MARK};{nonce};B{bel}'\n"
        "PS2=''\n"
    )


def command_shell(shell: str | None = None) -> str:
    """The shell a command runs in: *shell* (else ``$SHELL``) if it is one
    the hook knows -- bash, zsh, sh, dash -- else bash if it is installed,
    else ``/bin/sh``.  So a command means the same wherever it is run: on the
    command line's shell, or in a window of its own (``sh -c``)."""
    shell = shell or os.environ.get("SHELL") or "/bin/sh"
    if Path(shell).name not in ("bash", "zsh", "sh", "dash"):
        shell = _which("bash") or "/bin/sh"
    return shell


def shell_argv(shell: str, directory: Path, nonce: str,
               feeds_zoxide: bool = False) -> tuple[list[str], dict[str, str]]:
    """The command line and extra environment that start *shell* with the hook.

    The rc files are written into *directory*.  bash and zsh are integrated in
    their own terms; anything else -- fish, tcsh -- has no hook written for
    it, so bash stands in if it is installed and a POSIX ``sh`` otherwise.
    """
    shell = command_shell(shell)
    name = Path(shell).name
    if name == "bash":
        rc = directory / "bashrc"
        rc.write_text(_bash_rc(nonce, feeds_zoxide))
        # macOS's bash (3.2) opens every interactive shell with "The default
        # interactive shell is now zsh" and a support link, which would stand
        # in the console behind the panels; Apple's own switch keeps it quiet.
        return [shell, "--rcfile", str(rc), "-i"], (
            {"BASH_SILENCE_DEPRECATION_WARNING": "1"} if sys.platform == "darwin" else {})
    if name == "zsh":
        (directory / ".zshenv").write_text(_zsh_env())
        (directory / ".zshrc").write_text(_zsh_rc(nonce, feeds_zoxide))
        env = {"ZDOTDIR": str(directory)}
        if "ZDOTDIR" in os.environ:
            env["NAV_USER_ZDOTDIR"] = os.environ["ZDOTDIR"]
        return [shell, "-i"], env
    rc = directory / "shrc"
    rc.write_text(_sh_rc(nonce))
    return [shell, "-i"], {"ENV": str(rc)}


def shell_word(line: str, point: int) -> tuple[int, str, int]:
    """The word at *point* in *line* as a POSIX shell reads it: where it
    starts in *line*, its text with ``\\`` escapes and quotes taken off, and
    its index among the words before *point*.  A blank escaped or quoted is
    part of the word (``my\\ dir/``, ``'my dir/``); an unclosed quote runs to
    *point*, as a word being typed does.  After a blank the word is empty,
    starting at *point*."""
    text = line[:point]
    count, value, start, in_word, quote = 0, [], point, False, None
    index = 0
    while index < len(text):
        char = text[index]
        if quote is not None:
            if char == quote:
                quote = None
            elif quote == '"' and char == "\\" and index + 1 < len(text) and text[index + 1] in '"\\$`':
                index += 1
                value.append(text[index])
            else:
                value.append(char)
        elif char.isspace():
            if in_word:
                count, value, in_word = count + 1, [], False
            start = index + 1
        else:
            if not in_word:
                in_word, start = True, index
            if char == "\\" and index + 1 < len(text):
                index += 1
                value.append(text[index])
            elif char in "'\"":
                quote = char
            else:
                value.append(char)
        index += 1
    if not in_word:
        start = point
    return start, "".join(value), count


class Subshell:
    """The user's shell on a pty, driven by the command line.

    *screen* is the console's; everything the shell prints goes there except
    the marks and the prompt.  *on_output* is called after anything reached
    the screen, which is the console bumping its revision.  *on_finished* is
    called with the status and the shell's directory when a command the
    command line sent is done; *on_exit* when the shell itself goes, after
    which the next command starts another.  *on_prompt* is called with every
    prompt the shell prints, held back as it is, and the directory it was
    printed in.  *on_busy* is called with :attr:`busy` whenever it changes.
    """

    def __init__(
        self,
        screen: ConsoleScreen,
        *,
        shell: str | None = None,
        on_output: Callable[[], None] | None = None,
        on_finished: Callable[[int, Path | None], None] | None = None,
        on_exit: Callable[[int], None] | None = None,
        on_prompt: Callable[[bytes, Path | None], None] | None = None,
        on_busy: Callable[[bool], None] | None = None,
    ):
        self.screen = screen
        self.shell = shell or os.environ.get("SHELL") or "/bin/sh"
        self.on_output = on_output
        self.on_finished = on_finished
        self.on_exit = on_exit
        self.on_prompt = on_prompt
        self.on_busy = on_busy
        self._busy = False
        self.process: PtyProcess | None = None
        #: Where the shell last said it was, or None before its first prompt.
        self.cwd: Path | None = None
        #: The status of the last command, as the shell reported it.
        self.status = 0
        self._nonce = ""
        self._marks: re.Pattern[bytes] | None = None
        #: The bytes every mark of this shell's begins with.
        self._mark_start: bytes | None = None
        self._directory: str | None = None
        #: Bytes that may be the start of a mark, kept for the next read.
        self._tail = b""
        #: Inside the prompt, between the A and B marks.
        self._in_prompt = False
        #: The last prompt the shell printed, held back from the screen.
        self._prompt = b""
        #: The shell is at its prompt, reading.
        self._ready = False
        #: Swallow everything until the next D mark: a silent ``cd`` is running.
        self._silent = False
        #: Where :meth:`sync` last asked the shell to be, until it is sent.
        self._wanted: Path | None = None
        #: Where the silent ``cd`` :meth:`sync` sent is taking the shell,
        #: until the prompt it prints; and whether that ``cd`` is the line
        #: the shell is running now.
        self._following: Path | None = None
        self._following_sent = False
        #: What to send once the shell is ready: ``(text, mode)``, the mode one
        #: of ``"command"`` (echoed after the held-back prompt, as typed),
        #: ``"silent"`` (nothing shown until the prompt), ``"follow"`` (a
        #: silent ``cd`` from :meth:`sync`) and ``"reveal"``
        #: (nothing shown until the ``O`` mark -- the line that ran it stays
        #: hidden, what it draws does not).
        self._queue: list[tuple[str, str]] = []
        #: A ``"reveal"`` line is running: hidden until the O mark, and its
        #: end is no command finishing.
        self._revealing = False
        #: Whoever waits for the shell's history, oldest first, and for what
        #: atuin chose.
        self._histories: list[Callable[[list[str]], None]] = []
        self._chosen: Callable[[str], None] | None = None
        #: What the user's Up and Ctrl+R run in their own terminal: ``"atuin"``
        #: (Ctrl+R ``"fzf"`` too), or None for readline's history walk and
        #: reverse search; and their Alt+C and Ctrl+T, ``"fzf"`` or None.
        self.up_binding: str | None = None
        self.search_binding: str | None = None
        self.cd_binding: str | None = None
        self.file_binding: str | None = None
        #: The shell found fzf, so :meth:`pick` can run it.
        self.has_fzf = False
        #: Asked as each shell starts -- ``[interface] feed_zoxide`` -- whether
        #: Navigator tells zoxide where the panels go, when zoxide's own hook
        #: in the shell is made to do nothing.
        self.feeds_zoxide: Callable[[], bool] = lambda: False
        self._paste = False
        #: What the shell printed while parked (:meth:`park`), or None.
        self._parked: list[bytes] | None = None
        self._parked_size = self._parked_dropped = 0
        #: The line editor is zsh's, which reads a bracketed paste whenever.
        self._zle = False
        #: Whether the running shell can answer :meth:`complete`.
        self.can_complete = False
        #: Who is waiting for an answer to :meth:`complete`, oldest first: the
        #: shell answers queries in the order they were sent, and typing can
        #: send the next before the last is answered.
        self._completions: list[Callable[[int, list[str]], None]] = []
        #: Where everything the console is shown also goes, while the real
        #: terminal is lent to the shell (:meth:`start_relay`), or None.
        self.relay: Callable[[bytes], None] | None = None
        #: What the real terminal shows last, as far as the relay knows:
        #: ``"prompt"`` (the shell's prompt, nothing after it), ``"typed"``
        #: (keys typed at that prompt) or ``"other"``.
        self._relayed = "other"
        # What the program asks the terminal -- where the cursor is, what the
        # terminal is -- is answered by the screen, back down the pty.
        screen.respond = self.write

    @property
    def is_running(self) -> bool:
        """Whether the shell's process is running."""
        return self.process is not None and self.process.is_running

    @property
    def catching_up(self) -> bool:
        """A :meth:`sync` is on its way: the next prompt is printed where it asked."""
        return self.is_running and (self._wanted is not None or self._following is not None)

    # -- the process ---------------------------------------------------------

    def start(self, cwd: Path | None = None, columns: int = 80, lines: int = 24) -> None:
        """Start the shell if it is not running already."""
        if self.is_running:
            return
        self._cleanup()
        self._new_nonce()
        self._directory = tempfile.mkdtemp(prefix="navigator-shell-", dir=_temp_root())
        argv, extra = shell_argv(self.shell, Path(self._directory), self._nonce, self.feeds_zoxide())
        self._started_as(Path(argv[0]).name)
        env = dict(os.environ)
        for name in _LINE_EDITOR_VARIABLES:
            env.pop(name, None)
        env.update(extra)
        self.process = PtyProcess(
            argv,
            cwd=cwd,
            env=env,
            columns=columns,
            lines=lines,
            on_output=self._on_output,
            on_exit=self._on_exit,
        )
        try:
            self.process.start()
        except OSError:
            self.process = None
            self._cleanup()

    def _new_nonce(self) -> None:
        """A new shell's nonce, and the pattern its marks are found by."""
        self._nonce = secrets.token_hex(8)
        self._marks = re.compile(
            rb"\x1b\]%d;%s;([ABCDHORU])(?:;([^\x07\x1b]*))?(?:\x07|\x1b\\)"
            % (MARK, self._nonce.encode())
        )
        self._mark_start = b"\x1b]%d;%s;" % (MARK, self._nonce.encode())

    def _started_as(self, name: str) -> None:
        """What a new shell named *name* can do, and nothing of the last one's state."""
        self._zle = name == "zsh"
        #: Whether the hook defines ``__nav_complete``: bash's and zsh's do.
        self.can_complete = name in ("bash", "zsh")
        self._tail, self._prompt = b"", b""
        self._in_prompt = self._ready = self._silent = self.busy = self._paste = False

    @property
    def held_prompt(self) -> bytes:
        """The prompt last held back from the screen: what the command line shows."""
        return self._prompt

    def stop(self) -> None:
        """End the shell, and forget everything waiting on it."""
        if self.process is not None:
            self.process.terminate()
            self.process.close()
            self.process = None
        self._queue.clear()
        self._completions.clear()
        self._histories.clear()
        self._chosen = None
        self._revealing = False
        self.busy = False
        self._cleanup()

    def _cleanup(self) -> None:
        directory, self._directory = self._directory, None
        if directory is not None:
            shutil.rmtree(directory, ignore_errors=True)

    def set_size(self, columns: int, lines: int) -> None:
        """Tell the shell's terminal it is *columns* by *lines*."""
        if self.process is not None:
            self.process.set_size(columns, lines)

    def write(self, data: bytes) -> None:
        """Type *data* at whatever is running -- a key while a command runs."""
        if self.process is not None:
            self.process.write(data)

    def paste(self, text: str) -> None:
        """Paste *text* at whatever is running, bracketed if it asked for that."""
        data = text.encode()
        if self._paste:
            data = b"\x1b[200~" + data + b"\x1b[201~"
        self.write(data)

    # -- commands --------------------------------------------------------------

    def run(self, command: str, cwd: Path | None = None) -> None:
        """Run *command* in *cwd*, starting the shell if it has to be.

        Sent at once if the shell is at its prompt, and queued until it is
        otherwise -- which is every time on the first command, while the rc
        files are still loading.
        """
        if not self.is_running:
            # Started where the command is to run, so no cd is needed first.
            self.start(cwd, self.screen.columns, self.screen.lines)
            if not self.is_running:
                if self.on_finished is not None:
                    self.on_finished(127, self.cwd)
                return
        elif cwd is not None and cwd != self.cwd:
            self._queue.append((f" cd -- {shlex.quote(str(cwd))}", "silent"))
        self._queue.append((command, "command"))
        self.busy = True
        self._send_next()

    def complete(
        self,
        line: str,
        point: int,
        cwd: Path | None,
        callback: Callable[[int, list[str]], None],
    ) -> bool:
        """Ask the shell what the word at *point* in *line* could become.

        Asked silently, like the ``cd``: the query never reaches the history
        or the screen.  *callback* is called with where the word starts and
        the candidates, once, when the shell answers -- in *cwd*, where the
        command would run.  False, and no callback, if the shell cannot be
        asked: not running, running a command, or a shell with no hook.
        """
        if not self.is_running or self.busy or not self.can_complete:
            return False
        if cwd is not None and cwd != self.cwd:
            self._queue.append((f" cd -- {shlex.quote(str(cwd))}", "silent"))
        encoded = base64.b64encode(line.encode()).decode("ascii")
        start, word, index = shell_word(line, point)
        current = base64.b64encode(word.encode()).decode("ascii")
        self._queue.append((f" __nav_complete {encoded} {point} '{current}' {index}", "silent"))
        # The word starts where Navigator's reading says, its escapes counted:
        # the shell's own count is of the word with them taken off.
        self._completions.append(lambda _shell_start, found: callback(start, found))
        self._send_next()
        return True

    def set_environment(self, changes: dict[str, str | None]) -> bool:
        """Tell the running shell what Utilities > Edit environment changed:
        a line it runs unseen, as the ``cd`` is -- ``export`` and ``unset``.
        Only a shell with Navigator's hook in it is told, and that is bash or
        zsh whatever ``$SHELL`` says: a fish user's command line runs bash
        (:func:`command_shell`), which fish's ``set -gx`` would only make
        complain.  Another keeps its copy until it starts again, when it takes
        Navigator's own.  False if it was not told.
        """
        if not changes or not self.is_running or not self.can_complete:
            return False
        parts = []
        for name, value in changes.items():
            if value is None:
                parts.append(f"unset {shlex.quote(name)}")
            else:
                parts.append(f"export {name}={shlex.quote(value)}")
        self._queue.append((" " + "; ".join(parts), "silent"))
        self._send_next()
        return True

    def history(self, callback: Callable[[list[str]], None]) -> bool:
        """Ask for the shell's history, newest first -- what readline's Up walks.

        Silent, like :meth:`complete`.  False if the shell cannot be asked.
        """
        if not self.is_running or self.busy or not self.can_complete:
            return False
        self._queue.append((" __nav_history", "silent"))
        self._histories.append(callback)
        self._send_next()
        return True

    def search_history(self, line: str, args: list[str], callback: Callable[[str], None]) -> bool:
        """Run atuin's search on the console, as the user's Up or Ctrl+R would.

        Its interface is drawn on the console and gets every key while it runs
        -- :attr:`busy` is set, as for a command -- but the line that started
        it is never shown and its end finishes no command.  *callback* gets
        what was chosen: empty if the search was cancelled, and prefixed
        ``__atuin_accept__:`` if the user asked for it to run at once.
        """
        encoded = base64.b64encode(line.encode()).decode("ascii")
        words = " ".join(shlex.quote(arg) for arg in args)
        return self._reveal(f" __nav_atuin {encoded} {words}", callback)

    #: What :meth:`pick` can run fzf over.
    PICKS = ("history", "directories", "cd", "files")

    def pick(self, kind: str, line: str, callback: Callable[[str], None],
             listing: Path | None = None) -> bool:
        """Run fzf on the console over *kind* (:attr:`PICKS`), *line* its query.

        Run as :meth:`search_history` runs atuin: drawn on the console with
        every key while it runs, the line that started it never shown.
        *listing* is a file of Navigator's own entries, put before the shell's
        (``history``) or after zoxide's (``directories``).  *callback* gets
        what fzf printed -- a line for each choice, empty if it was cancelled.
        False if the shell cannot run it: no fzf, or no hook to run it with.
        """
        if kind not in self.PICKS or not self.has_fzf:
            return False
        encoded = base64.b64encode(line.encode()).decode("ascii")
        words = [kind, encoded] + ([str(listing)] if listing is not None else [])
        return self._reveal(" __nav_fzf " + " ".join(shlex.quote(word) for word in words), callback)

    def scratch(self, name: str) -> Path | None:
        """Where a file this shell alone reads -- a :meth:`pick` listing -- may
        be written: its own private directory, gone with it.  None while no
        shell runs."""
        return Path(self._directory) / name if self._directory is not None else None

    def _reveal(self, text: str, callback: Callable[[str], None]) -> bool:
        if not self.is_running or self.busy or not self.can_complete:
            return False
        self._queue.append((text, "reveal"))
        self._chosen = callback
        self.busy = True
        self._send_next()
        return True

    def sync(self, cwd: Path) -> None:
        """Send the shell to *cwd* silently, so its next prompt is printed there.

        At once if it is idle, and otherwise at its next prompt: a running
        command owns the shell, and one that has not started yet has no
        prompt to print.  The prompt that follows is what reaches
        *on_prompt*.
        """
        self._wanted = cwd
        self._follow()

    def _follow(self) -> None:
        wanted = self._wanted
        if wanted is None or not self.is_running or self.busy or self._queue:
            return
        # Asked for once: a directory the cd cannot reach would otherwise be
        # asked for again at every prompt the failed cd prints.
        self._wanted = None
        if wanted != self.cwd:
            self._following = wanted
            self._queue.append((f" cd -- {shlex.quote(str(wanted))}", "follow"))
            self._send_next()

    def _send_next(self) -> None:
        if not self._ready or not self._queue or self.process is None:
            return
        text, mode = self._queue.pop(0)
        self._ready = False
        silent = mode != "command"
        self._silent = silent
        self._revealing = mode == "reveal"
        self._following_sent = mode == "follow"
        if not silent:
            # The prompt the shell printed and we kept back, so the command
            # it is about to echo lands after it, as it would have typed.
            self._feed(self._prompt, relay=False)
            self._relay_prompt()
        data = text.encode()
        # zsh turns bracketed paste on in a write of its own *after* the
        # prompt, so at the B mark it has usually not been seen yet -- and a
        # command sent unbracketed then has its tabs taken for completion.
        # ZLE binds the paste sequence whether or not it has announced it, so
        # a line for zsh is always bracketed.  bash announces it before the
        # prompt, and is taken at its word.
        if (self._paste or self._zle) and not silent:
            # A tab is a completion request and a newline an Enter to a line
            # editor; pasted, the line is taken as written.
            data = b"\x1b[200~" + data + b"\x1b[201~"
        else:
            # Unbracketed -- macOS's bash 3.2 has no bracketed paste -- a tab
            # would be completed.  Ctrl+V before it is a literal next key to
            # readline, libedit and the terminal's own line editing alike.
            data = data.replace(b"\t", b"\x16\t")
        self.process.write(data + b"\r")

    @property
    def busy(self) -> bool:
        """A command the command line sent is running."""
        return self._busy

    @busy.setter
    def busy(self, value: bool) -> None:
        if value != self._busy:
            self._busy = value
            if self.on_busy is not None:
                self.on_busy(value)

    # -- output ----------------------------------------------------------------

    def park(self) -> None:
        """Keep what the shell prints from now on, unpainted, until
        :meth:`unpark` -- the user's shell while the console is root's
        (``Console.go_root``), so a background job of its own finishing
        does not land among the root shell's output."""
        if self._parked is None:
            self._parked, self._parked_size, self._parked_dropped = [], 0, 0

    def unpark(self) -> None:
        """What the shell printed while parked, painted now, in order, and
        read as it would have been then: its marks, its held-back prompt."""
        chunks, self._parked = self._parked, None
        for chunk in chunks or ():
            self._on_output(chunk)

    @property
    def parked(self) -> bool:
        """Whether the shell's output is being kept back (:meth:`park`)."""
        return self._parked is not None

    @property
    def parked_dropped(self) -> int:
        """Bytes the shell printed while parked that were not kept: the
        oldest, past :data:`_PARKED_LIMIT`."""
        return self._parked_dropped if self._parked is not None else 0

    def _on_output(self, data: bytes) -> None:
        if self._parked is not None:
            # At most _PARKED_LIMIT kept: the oldest reads go first.
            self._parked.append(data)
            self._parked_size += len(data)
            while self._parked_size > _PARKED_LIMIT and len(self._parked) > 1:
                dropped = len(self._parked.pop(0))
                self._parked_size -= dropped
                self._parked_dropped += dropped
            return
        if _PASTE_ON in data or _PASTE_OFF in data:
            self._paste = data.rfind(_PASTE_ON) > data.rfind(_PASTE_OFF)
        data = self._tail + data
        self._tail = b""
        # A mark cut off by the end of the read is kept for the next one.  A
        # program's own unended OSC is let go after 4K, so it cannot hold the
        # output back; ours always ends, however many reads it takes.
        cut = data.rfind(b"\x1b]")
        if cut != -1 and self._marks is not None:
            rest = data[cut:]
            ours = self._mark_start is not None and rest.startswith(self._mark_start)
            if (
                b"\x07" not in rest
                and b"\x1b\\" not in rest
                and len(rest) < (_MARK_LIMIT if ours else 4096)
            ):
                data, self._tail = data[:cut], rest
        position = 0
        if self._marks is not None:
            for match in self._marks.finditer(data):
                self._text(data[position : match.start()])
                position = match.end()
                self._mark(match.group(1), match.group(2))
        self._text(data[position:])

    def _text(self, data: bytes) -> None:
        if not data:
            return
        if self._in_prompt:
            self._prompt += data
            if self.relay is not None:
                # Typed at directly, the shell shows its own prompt.
                self.relay(data)
                self._relayed = "prompt"
        elif not self._silent:
            self._feed(data)

    def _feed(self, data: bytes, *, relay: bool = True) -> None:
        if data:
            self.screen.feed(data)
            if self.on_output is not None:
                self.on_output()
            if relay and self.relay is not None:
                self.relay(data)
                if self._relayed != "typed":
                    self._relayed = "other"

    # -- the real terminal ------------------------------------------------------

    def start_relay(self, relay: Callable[[bytes], None]) -> None:
        """Lend the shell the real terminal: Midnight Commander's subshell.

        From now on whatever the console would show -- the prompt included,
        which is no longer held back -- also goes to *relay*, and the keys
        come from :meth:`relay_input`.  The real terminal answers the
        program's queries itself, so the screen stops answering them.  An idle
        shell's prompt is shown at once, unless it is the last thing the
        terminal already shows.
        """
        self.relay = relay
        self.screen.respond = lambda data: None
        if self._ready and not self.busy:
            self._relay_prompt()

    def _relay_prompt(self) -> None:
        """Show the held-back prompt on the real terminal, once."""
        if self.relay is None or self._relayed == "prompt":
            return
        if self._relayed == "typed":
            # What was typed at the last one was abandoned with it: a new line.
            self.relay(b"\r\n")
        self.relay(self._prompt)
        self._relayed = "prompt"

    def stop_relay(self) -> None:
        """Take the real terminal back from the shell.

        A line typed at the prompt and not entered is cleared from the
        shell's editor (Ctrl+E, Ctrl+U -- end of line, then kill it back to
        the start, in both bash and zsh), so the next command the command
        line sends is not appended to it.
        """
        self.relay = None
        self.screen.respond = self.write
        if self._ready and not self.busy and self._relayed == "typed":
            self.write(b"\x05\x15")

    def relay_input(self, data: bytes) -> None:
        """Keys typed at the real terminal while the shell has it.

        A line entered at the prompt starts something this side did not send,
        so the shell is not taken to be ready again until its next prompt.
        """
        self.write(data)
        if self._ready and not self.busy:
            if b"\r" in data or b"\n" in data:
                self._ready = False
                self._relayed = "other"
            else:
                self._relayed = "typed"

    def _mark(self, kind: bytes, data: bytes | None) -> None:
        if kind == b"U":
            fields = [field.decode(errors="replace") or None
                      for field in (data or b"").split(b";")]
            fields += [None] * (6 - len(fields))
            self.up_binding, self.search_binding, self.cd_binding, self.file_binding = fields[:4]
            fuzzy.found("fzf", fields[4])
            fuzzy.found("zoxide", fields[5])
            self.has_fzf = fields[4] is not None
            return
        if kind == b"H":
            entries = _decode_list(data)
            if self._histories and entries is not None:
                self._histories.pop(0)(entries)
            return
        if kind == b"O":
            # What the revealed line draws from here on is the console's.
            self._silent = False
            return
        if kind == b"R":
            chosen, self._chosen = self._chosen, None
            try:
                text = base64.b64decode(data or b"").decode("utf-8", "replace")
            except (ValueError, binascii.Error):
                text = ""
            if chosen is not None:
                chosen(text)
            return
        if kind == b"C":
            start, _, encoded = (data or b"").partition(b";")
            try:
                candidates = base64.b64decode(encoded).decode("utf-8", "replace")
                where = int(start)
            except (ValueError, binascii.Error):
                return
            if self._completions:
                self._completions.pop(0)(where, [c for c in candidates.split("\0") if c])
            return
        if kind == b"D":
            status, _, cwd = (data or b"").partition(b";")
            try:
                self.status = int(status)
            except ValueError:
                self.status = 0
            path = Path(os.fsdecode(cwd)) if cwd else None
            if path is not None and path.is_absolute():
                self.cwd = path
            if self._revealing:
                # The history search is over, and it was no command: the
                # keys go back, and nothing is re-read.
                self._revealing = self._silent = False
                self.busy = False
            elif self._silent:
                self._silent = False
            elif self.busy and not self._queue:
                self.busy = False
                if self.on_finished is not None:
                    self.on_finished(self.status, self.cwd)
        elif kind == b"A":
            self._in_prompt = True
            self._prompt = b""
        elif kind == b"B":
            self._in_prompt = False
            self._ready = True
            if self._following_sent:
                self._following, self._following_sent = None, False
            if self.on_prompt is not None:
                self.on_prompt(self._prompt, self.cwd)
            self._send_next()
            self._follow()

    def _on_exit(self, status: int) -> None:
        self.process = None
        self._completions.clear()
        self._histories.clear()
        self._chosen = None
        self._revealing = False
        self._ready = False
        self._following, self._following_sent = None, False
        self._queue.clear()
        self._cleanup()
        was_busy, self.busy = self.busy, False
        if self.on_exit is not None:
            self.on_exit(status)
        if was_busy and self.on_finished is not None:
            self.on_finished(status, self.cwd)


#: How much a parked shell's output is kept of (:meth:`Subshell.park`).
_PARKED_LIMIT = 1 << 20

#: The variables a root console is sent from Navigator's environment -- the
#: helper keeps only these and the ``LC_*`` locale (``roothelper.CONSOLE_KEEP``).
_ROOT_SENT = ("COLORTERM", "LANG", "LANGUAGE", "TERM_PROGRAM", "TERM_PROGRAM_VERSION")


class RootSubshell(Subshell):
    """The console's shell as root (Utilities > *Elevate root access*).

    The root helper starts it -- root's own login shell, its environment and
    rc files, with the same hook -- on a pty it hands the master of back
    (``roothelper._Helper.console``), so everything a :class:`Subshell` does
    works on it unchanged.  Started in two halves, because asking the helper
    waits: :meth:`open` on a thread, :meth:`attach` on the loop.  It holds
    root access open while it lives (``ELEVATION.hold``), and is never
    restarted by :meth:`run`: one that ended is the user's shell's turn again.
    """

    def __init__(self, screen: ConsoleScreen, **kwargs: Any) -> None:
        super().__init__(screen, **kwargs)
        self._held = False

    def open(self, cwd: Path | None, columns: int, lines: int) -> tuple[int, int, str]:
        """Ask the helper for the shell: its pid, pty master and name.
        Blocking: on a thread.  Raises ``OSError``."""
        from navigator.lib.system.elevate import ELEVATION

        self._new_nonce()
        env = {name: os.environ[name] for name in _ROOT_SENT if name in os.environ}
        env.update({name: value for name, value in os.environ.items() if name.startswith("LC_")})
        env.update(TERM=DEFAULT_TERM, NAVIGATOR="1")
        (pid, name), fd = ELEVATION.call_fd(
            "console", nonce=self._nonce, cwd=str(cwd or Path.home()), columns=columns, lines=lines,
            env=env, feeds_zoxide=bool(self.feeds_zoxide()))
        return int(pid), fd, str(name)

    def attach(self, pid: int, fd: int, name: str, columns: int, lines: int) -> None:
        """Start reading the shell :meth:`open` was given, on the loop."""
        from navigator.lib.system.elevate import ELEVATION

        self._started_as(name)
        self.process = AttachedPty(fd, pid, columns=columns, lines=lines, on_output=self._on_output,
                                   on_exit=self._on_exit, on_signal=lambda signum: self._hang_up(pid))
        try:
            self.process.start()
        except (OSError, RuntimeError):
            self.process = None
            os.close(fd)
            raise
        ELEVATION.hold()
        self._held = True

    def start(self, cwd: Path | None = None, columns: int = 80, lines: int = 24) -> None:
        """Never from here: :meth:`open` and :meth:`attach` start it."""

    @staticmethod
    def _hang_up(pid: int) -> None:
        """The helper told to end *pid*, off the loop: the master let go of
        hangs it up already, this makes sure."""
        import threading

        from navigator.lib.system.elevate import ELEVATION

        def stop() -> None:
            try:
                ELEVATION.call("console_stop", pid=pid)
            except OSError:
                pass

        threading.Thread(target=stop, name="root-console-stop", daemon=True).start()

    def _let_go(self) -> None:
        if self._held:
            from navigator.lib.system.elevate import ELEVATION

            self._held = False
            ELEVATION.unhold()

    def stop(self) -> None:
        super().stop()
        self._let_go()

    def _on_exit(self, status: int) -> None:
        self._let_go()
        super()._on_exit(status)


def _decode_list(data: bytes | None) -> list[str] | None:
    """A mark's base64 of NUL-separated strings, or None if it is not one."""
    try:
        text = base64.b64decode(data or b"").decode("utf-8", "replace")
    except (ValueError, binascii.Error):
        return None
    return [entry for entry in text.split("\0") if entry]
