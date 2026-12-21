# Copyright 2026 Gentoo Authors
# Distributed under the terms of the GNU General Public License v2

EAPI=8

DISTUTILS_USE_PEP517=setuptools
PYTHON_COMPAT=( python3_{12..15} )

inherit desktop distutils-r1 optfeature xdg

DESCRIPTION="Recreation of the DOS Navigator two-panel file manager for terminals"
HOMEPAGE="
	https://navigatorfm.org/
	https://github.com/yogsagot/navigator/
"

# The live ebuild and a release's are this one file: packaging/gentoo/update.sh
# copies it under the release's version and writes the Manifest.  The source
# is GitHub's tarball, not the PyPI sdist, which lacks packaging/share/.
if [[ ${PV} == 9999 ]]; then
	inherit git-r3
	EGIT_REPO_URI="https://github.com/yogsagot/navigator.git"
else
	SRC_URI="
		https://github.com/yogsagot/navigator/archive/refs/tags/v${PV}.tar.gz
			-> ${P}.gh.tar.gz
	"
	S="${WORKDIR}/navigator-${PV}"
	KEYWORDS="~amd64"
fi

LICENSE="MIT"
SLOT="0"

RDEPEND="
	>=dev-python/arabic-reshaper-3.0[${PYTHON_USEDEP}]
	>=dev-python/markdown-it-py-3.0[${PYTHON_USEDEP}]
	>=dev-python/pygments-2.17[${PYTHON_USEDEP}]
	>=dev-python/pyte-0.8.2[${PYTHON_USEDEP}]
	>=dev-python/python-bidi-0.4.2[${PYTHON_USEDEP}]
	>=dev-python/pyyaml-6[${PYTHON_USEDEP}]
	>=dev-python/watchdog-6[${PYTHON_USEDEP}]
"

EPYTEST_PLUGINS=()
distutils_enable_tests pytest

python_test() {
	# The whole suite takes many minutes; these cover what differs here from
	# the other packages: the distribution's own libraries, python-bidi
	# among them.  Run from ${T} and without pyproject.toml's pythonpath
	# ("."), so they import the copy just installed, not the source tree's
	# (whose navigator/ has no docs/: setup.py maps it in).
	pushd "${T}" > /dev/null || die
	epytest -o addopts= -o pythonpath= \
		"${S}"/tests/test_bidi.py "${S}"/tests/test_bidi_editor.py \
		"${S}"/tests/test_graphemes.py "${S}"/tests/test_diff_window.py

	# The installed copy, run from outside the source tree: what proves its
	# assets (themes, Help) are found through importlib.resources.
	local version themes
	version=$("${EPYTHON}" -m navigator --version) || die
	[[ ${version} != *" from ${S}/"* ]] || die "ran the source tree's copy: ${version}"
	themes=$("${EPYTHON}" -m navigator --list-themes) || die
	grep -qx default <<< "${themes}" || die "no default theme in: ${themes}"
	popd > /dev/null || die
}

python_install_all() {
	distutils-r1_python_install_all
	domenu packaging/share/applications/org.navigatorfm.Navigator.desktop
	insinto /usr/share/metainfo
	doins packaging/share/metainfo/org.navigatorfm.Navigator.metainfo.xml
	doicon -s scalable packaging/share/icons/hicolor/scalable/apps/org.navigatorfm.Navigator.svg
	doman packaging/share/man/nav.1
}

pkg_postinst() {
	xdg_pkg_postinst
	optfeature "SSH (SFTP) links" dev-python/paramiko
	optfeature "passwords kept in the desktop keyring" dev-python/keyring
	optfeature "pictures other than PNG in the viewer and quick view" dev-python/pillow
	optfeature "pages, title and author of PDFs in Ctrl+L" dev-python/pypdf
	optfeature "7z and rar archives" app-arch/7zip
	optfeature "duration, streams and tags of audio and video files" media-video/ffmpeg
	optfeature "SquashFS images and AppImages as archives" sys-fs/squashfs-tools
}
