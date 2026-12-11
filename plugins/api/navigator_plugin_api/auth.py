"""A request's auth, applied: Basic, Bearer, an API key, OAuth2's client credentials.

:func:`apply` adds what a mode sends to the headers or the query, its fields
already filled in (``{{variables}}``).  OAuth2 asks its token endpoint first
(:func:`oauth2_token`), once: the token is kept for the session, per endpoint,
client and scope, until it expires.
"""

from __future__ import annotations

import base64
import time
from dataclasses import dataclass
from typing import Any, Mapping

#: How long before its expiry a kept token is fetched again, in seconds.
EARLY = 30.0


class AuthError(Exception):
    """An auth that cannot be applied: what is wrong, said to the user."""


@dataclass
class Token:
    """An OAuth2 access token and when it stops being good (``time.monotonic``; None: never said)."""

    access_token: str
    token_type: str = "Bearer"
    expires_at: float | None = None

    def fresh(self) -> bool:
        """Whether it is still good for a while."""
        return self.expires_at is None or time.monotonic() < self.expires_at - EARLY


#: The tokens fetched this session, by (endpoint, client id, scope).
TOKENS: dict[tuple[str, str, str], Token] = {}


def apply(mode: str, fields: Mapping[str, str], headers: list[tuple[str, str]],
          query: list[tuple[str, str]], *, token: Token | None = None) -> None:
    """*mode*'s auth added to *headers* or *query* (each a list of pairs, changed in place).

    An ``Authorization`` header already there is left alone: written by hand,
    it is the user's choice.  ``oauth2`` needs *token*."""
    has_authorization = any(key.lower() == "authorization" for key, _ in headers)
    if mode in ("none", "inherit", ""):
        return
    if mode == "basic":
        if not has_authorization:
            pair = f"{fields.get('username', '')}:{fields.get('password', '')}".encode("utf-8")
            headers.append(("Authorization", "Basic " + base64.b64encode(pair).decode("ascii")))
    elif mode == "bearer":
        if not has_authorization and fields.get("token"):
            headers.append(("Authorization", f"Bearer {fields['token']}"))
    elif mode == "apikey":
        key, value = fields.get("key", ""), fields.get("value", "")
        if not key:
            raise AuthError("The API key has no name")
        if fields.get("placement", "header") == "queryparams":
            query.append((key, value))
        else:
            headers.append((key, value))
    elif mode == "oauth2":
        if token is None:
            raise AuthError("No OAuth2 token")
        if not has_authorization:
            headers.append(("Authorization", f"{token.token_type or 'Bearer'} {token.access_token}"))
    else:
        raise AuthError(f"Unknown auth mode: {mode}")


def token_key(fields: Mapping[str, str]) -> tuple[str, str, str]:
    """What a fetched token is kept under."""
    return (fields.get("access_token_url", ""), fields.get("client_id", ""), fields.get("scope", ""))


def oauth2_token(fields: Mapping[str, str], client: Any, *, refresh: bool = False) -> Token:
    """The client-credentials token for *fields*, kept from before unless
    *refresh* or stale, else asked of ``access_token_url`` with *client* (an
    ``httpx.Client``).  :class:`AuthError` when it cannot be had.  On a thread."""
    grant = fields.get("grant_type", "client_credentials") or "client_credentials"
    if grant != "client_credentials":
        raise AuthError(f"OAuth2's {grant} grant is not supported; client_credentials is")
    url = fields.get("access_token_url", "")
    if not url:
        raise AuthError("OAuth2 needs an access token URL")
    key = token_key(fields)
    kept = TOKENS.get(key)
    if kept is not None and kept.fresh() and not refresh:
        return kept
    form = {"grant_type": "client_credentials", "client_id": fields.get("client_id", ""),
            "client_secret": fields.get("client_secret", "")}
    if fields.get("scope"):
        form["scope"] = fields["scope"]
    try:
        answer = client.post(url, data=form, headers={"Accept": "application/json"})
    except Exception as error:  # httpx's transport errors: said
        raise AuthError(f"The token endpoint could not be reached: {error}") from None
    if answer.status_code >= 400:
        raise AuthError(f"The token endpoint answered {answer.status_code}: {answer.text[:200]}")
    try:
        data = answer.json()
        access = str(data["access_token"])
    except (ValueError, KeyError, TypeError):
        raise AuthError("The token endpoint's answer has no access_token") from None
    expires = data.get("expires_in")
    token = Token(access, str(data.get("token_type") or "Bearer"),
                  time.monotonic() + float(expires) if isinstance(expires, (int, float)) else None)
    TOKENS[key] = token
    return token


__all__ = ["AuthError", "EARLY", "TOKENS", "Token", "apply", "oauth2_token", "token_key"]
