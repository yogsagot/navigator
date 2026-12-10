"""Amazon S3 for Navigator: buckets and their objects in a panel.

A plugin (``plugin.toml``'s entry is :class:`S3Plugin`) for ``s3://`` and
``s3+http://`` (:mod:`.drive`): Amazon S3 or any endpoint speaking its
protocol -- MinIO, Ceph, R2, B2, Wasabi, Spaces -- the buckets at the root,
prefixes as directories, through boto3.  Utilities > Link > *S3* is
Navigator's generic link manager, read through a ``LinkForm``: the host is
the endpoint, the login an access key or a ``~/.aws`` profile, the
directory starts with the bucket, and *Encrypt with TLS* chooses ``s3``
(HTTPS) or ``s3+http``.  Navigator's own drive until 2026-12-10.
"""

from __future__ import annotations

from navkit.i18n import tr

from navigator.plugin import Plugin

#: The module that speaks ``s3://`` and ``s3+http://``.
DRIVE = "navigator_plugin_s3.drive"
#: The scheme over HTTPS (the link entry's) and over plain HTTP (a MinIO on the next machine).
SECURE, PLAIN = "s3", "s3+http"
#: Amazon's endpoint, where a new link starts (:data:`.drive.AWS_HOST`, without importing boto3's module).
AWS_HOST = "s3.amazonaws.com"


def password(who: str, wrong: bool) -> str:
    """The question when a connection needs its password: S3's is the access key's secret."""
    return (tr("Wrong secret key for {who}. Try again:") if wrong else tr("Secret key for {who}:")).format(who=who)


def form():
    """How the link manager and the connect box read an S3 link's lines."""
    from navigator.lib.drives.sessions import LinkForm

    return LinkForm(plain=PLAIN, tls=tr("Encr~y~pt with TLS (HTTPS)"), rooted=True, start=AWS_HOST,
                    labels={"host": tr("End~p~oint"), "user": tr("Access ~k~ey"), "directory": tr("~B~ucket/dir")},
                    # The connect box (F2 on a saved link): Port is P~o~rt, Keep ~K~.
                    box_labels={"host": tr("~E~ndpoint"), "user": tr("~A~ccess key"),
                                "directory": tr("~B~ucket/dir")},
                    box_tls=tr("Encrypt with ~T~LS (HTTPS)"), password=password)


def register_schemes(register) -> None:
    """Both schemes through *register* -- ``Host.register_scheme``, or
    ``sessions.register_scheme`` in the tests: plain HTTP first, so the TLS
    box's other scheme is spoken when the link entry names it."""
    register(PLAIN, DRIVE, sign="S3", name="S3", hint="boto3")
    register(SECURE, DRIVE, sign="S3", name="S3", hint="boto3", caption=tr("S~3~ (Amazon S3)..."),
             manager=True, form=form())


class S3Plugin(Plugin):
    """What ``plugin.toml``'s entry names: the two schemes, with S3's link manager."""

    def register(self) -> None:
        register_schemes(self.host.register_scheme)
