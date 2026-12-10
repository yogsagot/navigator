"""The ``Project`` model: a folder opened as a project, and its tabs.

A model has no hand-written half, so its generated module is the class itself, imported by name: the
package's ``models`` needs it before the plugin's components are registered (and while they are built).
"""

from navigator_plugin_projects.project.project_nml import Project

__all__ = ["Project"]
