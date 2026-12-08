"""What the box means: a :class:`~navigator_plugin_photos.transform.Plan`."""

from __future__ import annotations

from typing import Any

from navkit.i18n import tr

from navml.widgets.dialog.control import escape_caption
from navml.widgets.dialog.dialog import Dialog

from navigator_plugin_photos.transform import FORMATS, Plan


class TransformDialog(Dialog):
    """The plan for the selected pictures, begun from *plan* (the last one used)."""

    def __init__(self, plan: Plan | None = None, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        plan = plan or Plan()
        self.operations.value = ((1 if plan.upright else 0) | (2 if plan.longest else 0)
                                 | (4 if plan.strip else 0) | (8 if plan.keep_times else 0))
        self.longest.value = str(plan.longest or 2048)
        self.kind.choices = [tr("Keep each picture's"), *FORMATS]
        self.kind.value = plan.format or self.kind.choices[0]
        self.quality.value = str(plan.quality)
        self.output.value = 0 if plan.replace else 1
        self.suffix.value = plan.suffix

    def build(self) -> Plan:
        """The plan, or ``ValueError`` saying what is wrong."""
        chosen = self.operations.value
        longest = 0
        if chosen & 2:
            try:
                longest = int(self.longest.value.strip())
            except ValueError:
                raise ValueError(tr("{text} is not a number").format(text=self.longest.value)) from None
            if longest < 16:
                raise ValueError(tr("The longest side must be 16 pixels or more"))
        try:
            quality = int(self.quality.value.strip() or "95")
        except ValueError:
            raise ValueError(tr("{text} is not a number").format(text=self.quality.value)) from None
        if not 1 <= quality <= 100:
            raise ValueError(tr("The quality is from 1 to 100"))
        replace = self.output.value == 0
        suffix = self.suffix.value.strip()
        if not replace and (not suffix or "/" in suffix):
            raise ValueError(tr("Give a suffix for the new files' names"))
        kind = self.kind.value if self.kind.value in FORMATS else ""
        plan = Plan(upright=bool(chosen & 1), longest=longest, strip=bool(chosen & 4), format=kind,
                    quality=quality, replace=replace, suffix=suffix or "_edited", keep_times=bool(chosen & 8))
        if not (plan.upright or plan.longest or plan.strip or plan.format):
            raise ValueError(tr("Choose something to do"))
        return plan

    def valid(self) -> bool:
        try:
            self.build()
        except ValueError as error:
            if self.application is not None:
                box = Dialog(title=tr("Error"), prompt=escape_caption(str(error)), buttons="ok")
                self.spawn(box.execute(self.application))
            return False
        return True

    def accept(self) -> Plan:
        return self.build()
