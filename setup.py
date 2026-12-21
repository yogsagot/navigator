"""The one thing ``pyproject.toml`` cannot say: Help's pages live in ``docs/``,
at the top of the repository where GitHub shows them, and are installed as
``navigator/docs/`` (the ``navigator-help`` skill, *Shipping*).

A package named for a directory outside its parent has to be listed by hand,
and ``[tool.setuptools.packages.find]`` cannot list what it does not find --
so the packages are named here, and everything else stays in
``pyproject.toml``.  No symbolic link: a clone on a system without them
would get a text file in its place.

Every directory that holds package data is listed as a package too, the data
directories with no ``__init__.py`` among them (``navigator.docs.<language>``,
``navigator.assets.keymaps``...): setuptools still ships one it was not told
of, but warns *Package would be ignored* -- a future release may stop.  Hence
``find_namespace_packages``, which finds a directory whether or not it has an
``__init__.py``.
"""

from setuptools import find_namespace_packages, setup

#: Never a package, even when a run left one behind in the tree.
_NOT_PACKAGES = ["*__pycache__*"]

setup(
    packages=[
        *find_namespace_packages(include=["navkit*", "navml*", "navigator*"], exclude=_NOT_PACKAGES),
        "navigator.docs",
        *(f"navigator.docs.{name}" for name in find_namespace_packages(where="docs", exclude=_NOT_PACKAGES)),
    ],
    package_dir={"navigator.docs": "docs"},
)
