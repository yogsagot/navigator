# Navigator for Homebrew: the template of the tap's Formula/navigator-fm.rb
# (github.com/yogsagot/homebrew-navigator).  The version, the tarball's hash
# and the resources are filled in by packaging/homebrew/update.py VERSION,
# which resolves the dependencies' sdists from PyPI; never edit the tap's copy.
#
# The source is the tag's tarball, not the PyPI sdist: the man page and the
# desktop files are in packaging/share/, which the sdist leaves out.  The
# venv's `nav' script runs with its own bin/ as sys.path[0], never the working
# directory, so it needs no -P; As root runs the venv's interpreter, which
# root can read.  The three extras (sftp, keyring, images) are left out:
# their compiled dependencies would make every install build Rust and C.
class NavigatorFm < Formula
  include Language::Python::Virtualenv

  desc "Recreation of the DOS Navigator two-panel file manager for terminals"
  homepage "https://navigatorfm.org/"
  url "https://github.com/yogsagot/navigator/archive/refs/tags/v@VERSION@.tar.gz"
  sha256 "@SHA256@"
  license "MIT"

  depends_on "python@3.13"
  # The official 7-Zip (7zz), which Navigator prefers: macOS's p7zip 7z takes
  # no password from standard input, so every encrypted 7z would read as wrong.
  depends_on "sevenzip"

@RESOURCES@
  def install
    virtualenv_install_with_resources
    man1.install "packaging/share/man/nav.1"
    (share/"applications").install "packaging/share/applications/org.navigatorfm.Navigator.desktop"
    (share/"metainfo").install "packaging/share/metainfo/org.navigatorfm.Navigator.metainfo.xml"
    (share/"icons/hicolor/scalable/apps").install "packaging/share/icons/hicolor/scalable/apps/org.navigatorfm.Navigator.svg"
  end

  test do
    assert_match "nav #{version} from #{libexec}", shell_output("#{bin}/nav --version")
    assert_match(/^default$/, shell_output("#{bin}/nav --list-themes"))
  end
end
