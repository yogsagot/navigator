"""Options > Settings > Services: the intervals say what they edit (``key:``); the service manager is read here."""

from __future__ import annotations

from typing import Any

from navkit.i18n import tr

from navigator.widgets.setup.settings_page import SettingsPage

from navigator_plugin_services.settings import ServicesData, settings


def manager_names() -> dict[str, str]:
    """``{shown name: manager}``, in ``ServicesData.MANAGERS``' order."""
    shown = {"auto": tr("Automatic (the one running)"), "systemd": "systemd", "openrc": "OpenRC",
             "runit": "runit", "sysvinit": "SysVinit"}
    return {shown[name]: name for name in ServicesData.MANAGERS}


class ServicesSettingsPage(SettingsPage):
    """``[plugin_services]``'s three settings."""

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        section = settings()
        self.managers = manager_names()
        self.services_manager.choices = list(self.managers)
        self.services_manager.value = next(
            (shown for shown, name in self.managers.items() if name == section.manager),
            self.services_manager.choices[0])
        self.services_manager.tooltip = tr("{doc} -- used from the next time Services opens").format(
            doc=section.tooltip("manager"))

    def accept(self) -> dict[str, Any]:
        values = super().accept()
        values["manager"] = self.managers.get(self.services_manager.value, settings().manager)
        return values
