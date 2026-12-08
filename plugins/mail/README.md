# Mail for Navigator

A Navigator plugin that opens `.eml` and `.mbox` files like archives: an mbox's messages as directories, each holding
`message.txt`, `message.html`, the raw `message.eml` and its attachments, to view with F3 and copy out with F5. Its
user's manual is [navigator_plugin_mail/docs/en/README.md](navigator_plugin_mail/docs/en/README.md), F1's page under
*Plugins* once it is installed.

It needs nothing beyond the standard library. It is **not** part of Navigator's own packages; users install it from
the plugin index:

```
nav plugin install mail
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/mail                      # Navigator with it loaded from here
nav plugin check plugins/mail                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/mail/tests  # its tests
```

| Module | What it is |
|---|---|
| `__init__.py` | The plugin: one `register_archive_reader`, and `[plugin_mail]` |
| `reader.py` | Sniffing, finding an mbox's messages, and `MailArchive`, a `members.ListedArchive` whose members are made from their message when read |
