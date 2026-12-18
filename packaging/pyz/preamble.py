"""nav.pyz's preamble: shiv runs it after unpacking, before Navigator is imported.

The archive's shebang is ``/usr/bin/env python3``, which may be older than
the 3.12 Navigator needs; without this the first sign of it would be a
SyntaxError from somewhere inside the package.  shiv's own bootstrap runs on
older interpreters, so this line is reached on them.
"""

import sys

#: The archive's path: shiv hands it over as a global, since runpy has made
#: sys.argv[0] this file's.
ARCHIVE = globals().get("archive", sys.argv[0])

if sys.version_info < (3, 12):
    found = ".".join(str(part) for part in sys.version_info[:3])
    sys.exit(f"nav.pyz: Navigator needs Python 3.12 or later, and {sys.executable} is {found}.\n"
             f"Run it with a newer one: python3.12 {ARCHIVE}")
