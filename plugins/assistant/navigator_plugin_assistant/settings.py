"""``[plugin_assistant]`` in ``navigator.ini``: the assistant plugin's own settings."""

from __future__ import annotations

from typing import cast

from navigator.settings import SETTINGS, Section, Setting

#: The models offered, most capable first.
MODELS = ("claude-opus-5-5", "claude-sonnet-5-5", "claude-haiku-5-5")
EFFORTS = ("low", "medium", "high")


class AssistantData(Section):
    """Which model answers, how hard it thinks, and what may be sent."""

    name = "plugin_assistant"
    title = "Assistant"

    model: str = Setting("claude-opus-5-5", doc="The Claude model that answers", choices=MODELS)
    effort: str = Setting("medium", doc="How much the model thinks before it answers: more is slower and costs more",
                          choices=EFFORTS)
    max_file_kib: int = Setting(256, doc="The most of a file sent, in KiB; a bigger one is asked about first")
    confirm: bool = Setting(True, doc="Ask before the first request of a session sends anything")
    api_key: str = Setting("", doc="The Anthropic API key, when it is not kept in the keyring (it is kept here as plain text)")


def settings() -> AssistantData:
    """The section, once the plugin registered it: ``SETTINGS.plugin_assistant``."""
    return cast(AssistantData, getattr(SETTINGS, AssistantData.name))
