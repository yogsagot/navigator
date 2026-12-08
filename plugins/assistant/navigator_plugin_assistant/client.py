"""The one module that speaks to Claude: a request made, its answer read,
its failures said in words a box can show.  Blocking -- every caller runs it
on a thread.

Claude Opus 5.5 is the default model; thinking is always on there, so
``[plugin_assistant] effort`` is what sets how much it thinks (sent every
time, since the model's own default is ``medium``).  For Opus 5.5 and Sonnet
5.5 a request carries Anthropic's server-side refusal fallbacks
(``fallbacks: "default"``, beta ``server-side-fallback-2026-07-01``): when a
safety classifier declines, the API re-runs it on a model it picks, inside
the same call.  A decline that remains is :class:`Refused`.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any

from navkit.i18n import tr

#: The models that take server-side refusal fallbacks.
FALLBACK_MODELS = frozenset({"claude-opus-5-5", "claude-sonnet-5-5"})
FALLBACK_BETA = "server-side-fallback-2026-07-01"
#: Room for the answer: thinking counts against it too.
MAX_TOKENS = 16000


class AssistantError(Exception):
    """What went wrong, in words for a box."""


class Refused(AssistantError):
    """The model declined to answer."""


def available() -> str | None:
    """Why the assistant cannot work here (no ``anthropic`` package), or None."""
    try:
        import anthropic  # noqa: F401
    except ImportError:
        return tr("The anthropic package is not installed: pip install anthropic")
    return None


def make_client(key: str | None) -> Any:
    """The SDK's client: with *key*, else finding its own credentials.  Tests put a fake here."""
    import anthropic

    return anthropic.Anthropic(api_key=key) if key else anthropic.Anthropic()


@dataclass
class Answer:
    text: str
    #: The answer was cut at the token limit.
    cut: bool = False
    #: The model that answered (a fallback model, when one took over).
    model: str = ""


def ask(system: str, prompt: str, *, model: str, effort: str, key: str | None,
        schema: dict[str, Any] | None = None) -> Answer:
    """*prompt* asked under *system*; the answer's text (with *schema*, JSON
    matching it).  Raises :class:`Refused` and :class:`AssistantError`."""
    import anthropic

    output_config: dict[str, Any] = {"effort": effort}
    if schema is not None:
        output_config["format"] = {"type": "json_schema", "schema": schema}
    request: dict[str, Any] = {
        "model": model, "max_tokens": MAX_TOKENS, "system": system,
        "messages": [{"role": "user", "content": prompt}], "output_config": output_config,
    }
    try:
        client = make_client(key)
        if model in FALLBACK_MODELS:
            response = client.beta.messages.create(betas=[FALLBACK_BETA], fallbacks="default", **request)
        else:
            response = client.messages.create(**request)
    except anthropic.AuthenticationError as error:
        raise AssistantError(tr("Anthropic refused the API key: set one in Options > Settings > Assistant")) from error
    except anthropic.PermissionDeniedError as error:
        raise AssistantError(tr("The API key may not use {model}").format(model=model)) from error
    except anthropic.RateLimitError as error:
        wait = error.response.headers.get("retry-after", "") if error.response is not None else ""
        raise AssistantError(tr("Too many requests: try again in {seconds} seconds").format(
            seconds=wait or "60")) from error
    except anthropic.BadRequestError as error:
        raise AssistantError(tr("Anthropic did not take the request: {reason}").format(reason=error.message)) from error
    except anthropic.APIStatusError as error:
        raise AssistantError(tr("Anthropic's service failed ({status}): try again later").format(
            status=error.status_code)) from error
    except anthropic.APIConnectionError as error:
        raise AssistantError(tr("Anthropic's service cannot be reached: {reason}").format(reason=error)) from error
    except TypeError as error:
        # No credentials anywhere: the SDK says so when it is asked to send.
        if "api_key" in str(error) or "auth" in str(error).lower():
            raise AssistantError(tr("No API key: set one in Options > Settings > Assistant")) from error
        raise
    if response.stop_reason == "refusal":
        details = getattr(response, "stop_details", None)
        reason = getattr(details, "explanation", None) or ""
        raise Refused(tr("The model declined to answer.") + (f"\n{reason}" if reason else ""))
    text = "".join(block.text for block in response.content if getattr(block, "type", "") == "text")
    return Answer(text, response.stop_reason == "max_tokens", getattr(response, "model", model))


def ask_json(system: str, prompt: str, schema: dict[str, Any], **options: Any) -> dict[str, Any]:
    """:func:`ask` with *schema*, its answer parsed."""
    answer = ask(system, prompt, schema=schema, **options)
    try:
        found = json.loads(answer.text)
    except ValueError as error:
        raise AssistantError(tr("The answer was not what was asked for")) from error
    if not isinstance(found, dict):
        raise AssistantError(tr("The answer was not what was asked for"))
    return found
