# Containers and Android for Navigator

A Navigator plugin for `docker://[user@]container/path`, `podman://...` and `adb://serial/path`: a running container's
files through `docker exec` / `podman exec`, an Android device's through `adb shell -T` -- every step a process,
through Navigator's `ExecDrive` -- with a link manager listing what runs or is attached now, and a remote shell
there. They were Navigator's own drives until 2026-12-10. Its user's manual is
[navigator_plugin_containers/docs/en/README.md](navigator_plugin_containers/docs/en/README.md), F1's page under
*Plugins* once it is installed.

It needs `docker`, `podman` or `adb` (any of them; each entry is greyed without its command). It is **not** part of
Navigator's own packages; users install it from the plugin index:

```
nav plugin install containers
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/containers                      # Navigator with it loaded from here
nav plugin check plugins/containers                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/containers/tests  # its tests, against fake_engine.py
```

| Module | What it is |
|---|---|
| `__init__.py` | The plugin: three schemes, each with Navigator's generic link manager read through a `sessions.LinkForm`, a live list (`live=`), a remote shell (`shell=`, `closes=`, `LinkForm.shell_title`) |
| `docker.py` | `DockerDrive(ExecDrive)`: `docker exec`, `inspect` to connect, `ps` for the live list; `connect_engine` for either engine |
| `podman.py` | `docker.py` with `podman` spoken through |
| `adb.py` | `AdbDrive(ExecDrive)`: `adb shell -T`, adb found on `PATH` or in an Android SDK, `devices -l` for the live list |
| `tests/fake_engine.py` | A stand-in `docker`, `podman` and `adb` that runs what it is given on this machine |
