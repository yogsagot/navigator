# Encryption for Navigator

A Navigator plugin for File > Encoding > *Encryption*: the tagged files -- a tagged directory's to the bottom, on
any drive -- encrypted with GnuPG (`gpg`) or `age` to a passphrase or to recipients' keys, and decrypted again, each
written beside itself. It was Navigator's own until 2026-12-10; its submenu keeps its place after *Checksums*, and
its commands their names. Its user's manual is
[navigator_plugin_encryption/docs/en/README.md](navigator_plugin_encryption/docs/en/README.md), in every language
Navigator's Help has.

It needs `gpg` or `age` (with `age-plugin-batchpass` for age passphrases); a missing one is greyed. It is **not** part
of Navigator's own packages; users install it from the plugin index:

```
nav plugin install encryption
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/encryption                      # Navigator with it loaded from here
nav plugin check plugins/encryption                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/encryption/tests  # its tests (those needing gpg or age skipped without them)
```

After editing its `.nml`, in `plugins/encryption`: `PYTHONPATH=.:../.. ../../venv/bin/python -m navml build
navigator_plugin_encryption`. Its Help pictures: `./venv/bin/python tools/screenshot.py --only encryption`.

| Module | What it is |
|---|---|
| `__init__.py` | The plugin: the two commands with their refusals, the settings section and page, the submenu in its old place |
| `encrypt.py` | The model: planning, `gpg`/`age` run on a thread with the passphrase on a pipe, reading and writing through any drive |
| `operations.py` | Encrypt and Decrypt over a panel, through the `Manager`'s public operation helpers |
| `encrypt_dialog/` | The Encrypt box: program, passphrase or recipients (gpg's keys picked), armor, delete originals |
| `settings.py`, `settings_page/` | `[plugin_encryption]` and Options > Settings > Encryption (the age identity files) |
