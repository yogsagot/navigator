# SMB (Windows shares) for Navigator

A Navigator plugin for `smb://host/share/path`: a Windows or Samba share's files in a panel, through smbprotocol's `smbclient`; a server's shares listed by `srvsvc`'s `NetrShareEnum` over the `IPC$` pipe. It was Navigator's own until 2026-12-10. Its user's manual is
[navigator_plugin_smb/docs/en/README.md](navigator_plugin_smb/docs/en/README.md), F1's page under *Plugins* once it
is installed.

It needs `smbprotocol` (with the compiled `cryptography`), which installing it brings; it was the `navigator-fm[smb]` extra. It is **not** part of Navigator's own packages; users install it from the plugin index:

```
nav plugin install smb
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/smb                      # Navigator with it loaded from here
nav plugin check plugins/smb                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/smb/tests  # its tests (against a stand-in `smbclient`: no SMB server is needed)
```

| Module | What it is |
|---|---|
| `__init__.py` | The plugin: `smb` registered with Navigator's generic link manager read through a `sessions.LinkForm` (the share as the directory's first name) |
| `drive.py` | `SmbDrive`: UNC names, a session a connection, the shares at the root |
| `dcerpc.py` | Just enough DCE/RPC to ask a server for its shares |
