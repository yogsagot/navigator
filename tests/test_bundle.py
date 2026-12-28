"""navigator.lib.system.bundle: telling an AppImage's own variables from a stray one, taking
them out of the environment, and what As root runs then (elevate's argv and code paths)."""

import pytest

from navigator.lib.system import bundle, elevate


@pytest.fixture
def image(tmp_path, monkeypatch):
    """A fake AppImage: the image file, its mount with an interpreter in it, the runtime's environment."""
    monkeypatch.setattr(bundle, "APPIMAGE", None)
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
    assert bundle.adopt(environ, python) == file
    assert environ == {"HOME": "/home/u"}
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
    assert bundle.adopt(environ, python) is None and "APPDIR" in environ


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
