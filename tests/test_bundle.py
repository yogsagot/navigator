"""navigator.lib.system.bundle: telling an AppImage's own variables from a stray one, taking
them out of the environment, and what As root runs then (elevate's argv and code paths)."""

import pytest

from navigator.lib.system import bundle, elevate


@pytest.fixture
def image(tmp_path, monkeypatch):
    """A fake AppImage: the image file, its mount with an interpreter in it, the runtime's environment."""
    monkeypatch.setattr(bundle, "APPIMAGE", None)
    monkeypatch.setattr(bundle, "KIND", None)
    monkeypatch.setattr(bundle, "_TAKEN", {})
    # adopt() would patch the real ssl.SSLContext for the rest of the session.
    monkeypatch.setattr(bundle, "_load_certificates_from", lambda cafile: None)
    file = tmp_path / "Navigator-x86_64.AppImage"
    file.write_bytes(b"")
    mount = tmp_path / ".mount_abc"
    (mount / "usr" / "bin").mkdir(parents=True)
    python = mount / "usr" / "bin" / "python3.12"
    python.write_bytes(b"")
    environ = {"APPIMAGE": str(file), "APPDIR": str(mount), "ARGV0": "./nav", "OWD": "/home/u", "HOME": "/home/u"}
    return file, str(python), environ


def test_the_runtime_variables_are_taken_out_and_given_back_to_a_restart(image):
    file, python, environ = image
    assert bundle.adopt(environ, python) == "appimage" and bundle.APPIMAGE == file
    assert environ == {"HOME": "/home/u"}
    assert bundle.description() == f", AppImage {file}"
    restored = bundle.restore_environment(environ)
    assert restored["APPIMAGE"] == str(file) and restored["ARGV0"] == "./nav" and environ == {"HOME": "/home/u"}


def test_a_stray_appimage_variable_is_passed_through(image, tmp_path):
    file, _, environ = image
    outside = tmp_path / "python3"
    outside.write_bytes(b"")
    before = dict(environ)
    assert bundle.adopt(environ, str(outside)) is None
    assert environ == before and bundle.restore_environment(environ) == before


def test_a_missing_image_file_is_not_an_appimage(image):
    file, python, environ = image
    file.unlink()
    assert bundle.adopt(environ, python) is None and "APPDIR" in environ and bundle.description() == ""


def test_as_root_runs_the_image_file_and_names_it(image, monkeypatch):
    file, python, environ = image
    bundle.adopt(environ, python)
    manager = elevate.Elevation()
    monkeypatch.setattr(manager, "command", None)
    assert manager.argv("sudo") == ["sudo", "-S", "-p", elevate.MARKER, "--", str(file), "--navigator-root-helper"]
    assert manager.argv("pkexec") == ["pkexec", str(file), "--navigator-root-helper"]
    assert elevate.code_paths() == [file]
    assert elevate.untrusted_code() == file  # the user's own file, said in the question


def test_outside_an_appimage_the_helper_is_this_interpreter(monkeypatch):
    monkeypatch.setattr(bundle, "APPIMAGE", None)
    monkeypatch.setattr(bundle, "KIND", None)
    manager = elevate.Elevation()
    monkeypatch.setattr(manager, "command", None)
    assert manager.argv("pkexec")[1:4] == [elevate.sys.executable, "-I", "-B"]


def test_tls_falls_back_to_the_image_certificates(tmp_path, monkeypatch):
    monkeypatch.setattr(bundle, "HOST_CERTIFICATES", (str(tmp_path / "none.crt"),))
    assert bundle.certificates(str(tmp_path)) is None
    own = tmp_path / bundle.IMAGE_CERTIFICATES
    own.parent.mkdir(parents=True)
    own.write_text("")
    assert bundle.certificates(str(tmp_path)) == str(own)
    host = tmp_path / "host.crt"
    host.write_text("")
    monkeypatch.setattr(bundle, "HOST_CERTIFICATES", (str(host),))
    assert bundle.certificates(str(tmp_path)) == str(host)


def test_default_contexts_also_trust_the_bundle(monkeypatch):
    import ssl

    monkeypatch.setattr(ssl.SSLContext, "load_default_certs", ssl.SSLContext.load_default_certs)
    loaded = []
    monkeypatch.setattr(ssl.SSLContext, "load_verify_locations",
                        lambda self, cafile=None, capath=None, cadata=None: loaded.append(cafile))
    bundle._load_certificates_from("/some/ca.pem")
    ssl.create_default_context()
    assert loaded == ["/some/ca.pem"]


@pytest.fixture
def snap(tmp_path, monkeypatch):
    """A fake classic snap: its mount with an interpreter in it, and snapd's environment."""
    monkeypatch.setattr(bundle, "APPIMAGE", None)
    monkeypatch.setattr(bundle, "KIND", None)
    monkeypatch.setattr(bundle, "_TAKEN", {})
    loaded = []
    monkeypatch.setattr(bundle, "_load_certificates_from", loaded.append)
    root = tmp_path / "snap" / "navigator-fm" / "7"
    python = root / "opt" / "python3.12" / "bin" / "python3.12"
    python.parent.mkdir(parents=True)
    python.write_bytes(b"")
    environ = {"SNAP": str(root), "SNAP_NAME": "navigator-fm", "SNAP_REVISION": "7", "SNAP_USER_DATA": "/home/u/snap",
               "SNAPPY_KEEP": "x", "HOME": "/home/u"}
    return root, str(python), environ, loaded


def test_a_snaps_variables_are_taken_out_and_given_back(snap):
    root, python, environ, loaded = snap
    assert bundle.adopt(environ, python) == "snap" and bundle.APPIMAGE is None
    assert environ == {"SNAPPY_KEEP": "x", "HOME": "/home/u"}
    assert bundle.restore_environment(environ)["SNAP_REVISION"] == "7"
    assert bundle.description() == ", snap revision 7"
    assert len(loaded) == 1  # the TLS hook, as for an AppImage


def test_a_stray_snap_variable_is_passed_through(snap, tmp_path):
    _, _, environ, _ = snap
    before = dict(environ)
    assert bundle.adopt(environ, str(tmp_path / "elsewhere" / "python3")) is None and environ == before


def test_a_users_own_certificates_are_left_alone(snap):
    _, python, environ, loaded = snap
    environ["SSL_CERT_FILE"] = "/mine.pem"
    bundle.adopt(environ, python)
    assert loaded == [] and environ["SSL_CERT_FILE"] == "/mine.pem"


def test_in_a_snap_as_root_runs_the_interpreter_as_elsewhere(snap, monkeypatch):
    _, python, environ, _ = snap
    bundle.adopt(environ, python)
    manager = elevate.Elevation()
    monkeypatch.setattr(manager, "command", None)
    assert manager.argv("pkexec")[1:4] == [elevate.sys.executable, "-I", "-B"]
