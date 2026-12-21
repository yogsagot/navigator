# Copyright 2026 Gentoo Authors
# Distributed under the terms of the GNU General Public License v2

EAPI=8

DISTUTILS_USE_PEP517=hatchling
# The sdist's PyPI attestation names this repository (pkgcheck asked for it).
PYPI_VERIFY_REPO=https://github.com/mpcabd/python-arabic-reshaper
PYTHON_COMPAT=( python3_{12..15} )

inherit distutils-r1 pypi

DESCRIPTION="Reconstruct Arabic text for applications that do not shape it"
HOMEPAGE="
	https://github.com/mpcabd/python-arabic-reshaper/
	https://pypi.org/project/arabic-reshaper/
"

LICENSE="MIT"
SLOT="0"
KEYWORDS="~amd64"

# The sdist carries no tests; the import is checked.
