"""Where the API key is kept: the desktop's keyring first, else
``ANTHROPIC_API_KEY``, else ``[plugin_assistant] api_key`` (plain text, so
the settings page warns).  None of them set is not an error by itself: the
SDK has ways of its own (``ANTHROPIC_AUTH_TOKEN``, an ``ant auth login``
profile), and an absent credential is said when a request is refused."""

from __future__ import annotations

import os

from navigator_plugin_assistant.settings import settings

#: The keyring account the key is kept under (Navigator's keyring service).
ACCOUNT = "plugin_assistant:api_key"


def keyring_key() -> str | None:
    from navigator.lib.drives import credentials

    if not credentials.keyring_available():
        return None
    import keyring

    try:
        return keyring.get_password(credentials.KEYRING_SERVICE, ACCOUNT)
    except Exception:  # any backend's refusal: as if none were kept
        return None


def api_key() -> str | None:
    """The key to send, or None to let the SDK find its own credentials."""
    return keyring_key() or os.environ.get("ANTHROPIC_API_KEY") or settings().api_key or None


def where_kept() -> str:
    """``keyring``, ``environment``, ``settings`` or ``""``: where :func:`api_key` found it."""
    if keyring_key():
        return "keyring"
    if os.environ.get("ANTHROPIC_API_KEY"):
        return "environment"
    return "settings" if settings().api_key else ""


def keep_in_keyring(key: str) -> str | None:
    """*key* in the keyring; None once it is, else why not."""
    from navigator.lib.drives import credentials

    if not credentials.keyring_available():
        return "no keyring is installed"
    import keyring

    try:
        if key:
            keyring.set_password(credentials.KEYRING_SERVICE, ACCOUNT, key)
        else:
            try:
                keyring.delete_password(credentials.KEYRING_SERVICE, ACCOUNT)
            except Exception:
                pass
    except Exception as error:  # noqa: BLE001 - a backend's refusal, said
        return " ".join(str(error).split()) or type(error).__name__
    return None
