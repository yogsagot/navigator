"""An environment's secret values: kept in the desktop's keyring, never in the collection's files.

An environment names its secrets in ``vars:secret``; their values are not in
``environments/NAME.bru`` (which is meant for git), but in the keyring, under
Navigator's service (``navigator.lib.drives.credentials.KEYRING_SERVICE``) and an
account of the collection's folder, the environment and the name.  With no
keyring, or nothing kept there, a secret falls back to the collection's
``.env`` -- which Bruno's own convention keeps out of git -- by the same name.
"""

from __future__ import annotations

from pathlib import Path

#: What every account the plugin keeps starts with.
PREFIX = "plugin_api"


def account(root: Path, environment: str, name: str) -> str:
    """The keyring account secret *name* of *environment* in the collection at *root* is kept under."""
    return f"{PREFIX}:{root}:{environment}:{name}"


def available() -> bool:
    """Whether a keyring is there to keep secrets in."""
    from navigator.lib.drives import credentials

    return credentials.keyring_available()


def get(root: Path, environment: str, name: str) -> str | None:
    """Secret *name*'s value from the keyring, or None (no keyring, nothing kept, a backend's refusal)."""
    from navigator.lib.drives import credentials

    if not credentials.keyring_available():
        return None
    import keyring

    try:
        return keyring.get_password(credentials.KEYRING_SERVICE, account(root, environment, name))
    except Exception:  # any backend's refusal: as if none were kept
        return None


def put(root: Path, environment: str, name: str, value: str) -> str | None:
    """*value* kept as secret *name* -- removed when empty; None once done, else why not."""
    from navigator.lib.drives import credentials

    if not credentials.keyring_available():
        return "no keyring is installed"
    import keyring

    key = account(root, environment, name)
    try:
        if value:
            keyring.set_password(credentials.KEYRING_SERVICE, key, value)
        else:
            try:
                keyring.delete_password(credentials.KEYRING_SERVICE, key)
            except Exception:
                pass
    except Exception as error:  # noqa: BLE001 - a backend's refusal, said
        return " ".join(str(error).split()) or type(error).__name__
    return None


def values(root: Path, environment: str, names: list[str], dotenv: dict[str, str]) -> dict[str, str]:
    """Each of *names*' values: the keyring's, else *dotenv*'s by the same name; a name with neither is left out."""
    found = {}
    for name in names:
        value = get(root, environment, name)
        if value is None:
            value = dotenv.get(name)
        if value is not None:
            found[name] = value
    return found


__all__ = ["PREFIX", "account", "available", "get", "put", "values"]
