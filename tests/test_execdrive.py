"""What every drive made of commands has in common (``navigator/lib/drives/execdrive.py``):
``stat``'s lines, busybox's owners, a listing's links and free space, the tools' words as an
errno, ``touch``'s stamps.  The drives themselves -- Docker, Podman, Android -- are the
containers plugin's (``plugins/containers``), and Kubernetes the k8s plugin's."""

from __future__ import annotations

import errno
import stat

import pytest

from navigator.lib.drives import execdrive


# -- parsing ----------------------------------------------------------------------------------------


GNU = (
    "41ed 4096 1700000000 1700000001 1000 1000 2 11 me me sub\n"
    "81a4 5 1700000100 1700000101 1000 1000 1 12 me me a b.txt\n"
    "a1ff 5 1700000200 1700000201 1000 1000 1 13 me me link\n"
    "81a4 0 1700000300 1700000301 0 0 1 14 root root two\nlines\n"
)


def test_stat_lines_are_read_with_spaces_and_newlines_in_names():
    found = execdrive.parse_stat(GNU.rstrip("\n"))
    assert [each.name for each in found] == ["sub", "a b.txt", "link", "two\nlines"]
    assert stat.S_ISDIR(found[0].st_mode) and found[1].st_size == 5
    assert stat.S_ISLNK(found[2].st_mode)
    assert found[1].st_mtime == 1700000100 and found[1].owner == "me:me"
    assert found[3].st_uid == 0 and found[3].st_ino == 14


def test_busybox_names_unknown_owners_by_number():
    found = execdrive.parse_stat("81a4 3 1 2 1234 1234 1 7 1234 1234 x")
    assert found[0].owner == "1234:1234"


def test_a_listing_follows_its_links_and_says_the_free_space():
    text = (GNU.replace("two\nlines\n", "two\n") + execdrive.LINKS_MARK + "\n" + "41ed 4096 1700000500\n"
            "sub\n" + execdrive.FREE_MARK + "\n" + "overlay 1000 10 990 1% /\n")
    stats, space = execdrive.parse_listing(text)
    link = stats[2]
    assert link.target == (0o40755, 4096, 1700000500.0) and link.link_text == "sub"
    assert space == (990 * 1024, "/")


def test_a_dangling_link_has_no_target():
    text = "a1ff 3 1 1 0 0 1 1 root root gone\n" + execdrive.LINKS_MARK + "\n-\nnowhere\n"
    stats, space = execdrive.parse_listing(text)
    assert stats[0].target is None and stats[0].link_text == "nowhere" and space is None


@pytest.mark.parametrize("words, code", [
    ("stat: cannot stat '/x': No such file or directory", errno.ENOENT),
    ("rmdir: '/d': Directory not empty", errno.ENOTEMPTY),
    ("mkdir: can't create directory 'x': File exists", errno.EEXIST),
    ("/x: Permission denied", errno.EACCES),
    ("rm: can't remove 'x': Read-only file system", errno.EROFS),
    ("ln: x: Symbolic link loop", errno.ELOOP),
    ("something odd", errno.EIO),
])
def test_a_tool_s_words_are_an_errno(words, code):
    error = execdrive.os_error(words, "/x")
    assert error.errno == code and error.filename == "/x"
    if code == errno.ENOENT:
        assert isinstance(error, FileNotFoundError)


def test_stamps_are_touch_s_in_utc():
    assert execdrive.stamp(0) == "197001010000.00"
    assert execdrive.stamp(1700000000.7) == "202311142213.20"
