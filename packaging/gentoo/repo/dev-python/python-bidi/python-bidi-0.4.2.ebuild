# Copyright 2026 Gentoo Authors
# Distributed under the terms of the GNU General Public License v2

EAPI=8

DISTUTILS_USE_PEP517=setuptools
# The sdist predates PEP 625: python-bidi-0.4.2.tar.gz, not python_bidi-.
PYPI_NO_NORMALIZE=1
PYTHON_COMPAT=( python3_{12..15} )

inherit distutils-r1 pypi

DESCRIPTION="Pure-Python implementation of the Unicode Bidirectional Algorithm"
HOMEPAGE="
	https://github.com/MeirKriheli/python-bidi/
	https://pypi.org/project/python-bidi/
"

# 0.4.2 is the last release without a compiled half: 0.5 and later are Rust
# (with every crate to be listed here), and keep the same pure-Python
# bidi.algorithm beside it, which is what app-misc/navigator-fm runs.
LICENSE="LGPL-3+"
SLOT="0"
KEYWORDS="~amd64"

RDEPEND="
	dev-python/six[${PYTHON_USEDEP}]
"

distutils_enable_tests unittest
