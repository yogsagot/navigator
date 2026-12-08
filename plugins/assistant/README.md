# Assistant for Navigator

A Navigator plugin that asks Claude to explain or summarise a file, to write a shell command from a description (put
on the command line, never run), and to write a commit message in the git plugin's Commit window. It sends only when
one of its commands is chosen. Its user's manual is
[navigator_plugin_assistant/docs/en/README.md](navigator_plugin_assistant/docs/en/README.md), F1's page under
*Plugins* once it is installed.

It needs the `anthropic` package and an Anthropic API key. It is **not** part of Navigator's own packages; users
install it from the plugin index:

```
nav plugin install assistant
```

## Working on it

From Navigator's repository root, with its virtual environment (`anthropic` is in `requirements-dev.txt`):

```
nav --plugin-dev plugins/assistant                      # Navigator with it loaded from here
python -m navml build navigator_plugin_assistant        # after changing a .nml (run in plugins/assistant, PYTHONPATH=.:../..)
nav plugin check plugins/assistant                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/assistant/tests  # its tests: no request leaves the machine
```

| Module | What it is |
|---|---|
| `__init__.py` | The plugin: commands, menus, the settings page, the git plugin's message source when it is there |
| `client.py` | The only module that speaks to Claude: the request (Claude Opus 5.5 by default, the effort setting, server-side refusal fallbacks for Opus and Sonnet), refusals, the SDK's errors in words for a box |
| `actions.py` | The commands: what is gathered and sent, the session's one question, the answers shown |
| `prompts.py` | The system prompts and the command's JSON schema |
| `keys.py` | The API key: keyring, environment, settings |
| `settings.py`, `settings_page/` | `[plugin_assistant]` and its page |

The tests replace `client.make_client` with a fake that records each request (`tests/conftest.py`), so they check
what would be sent, and that nothing is sent unasked, without a key or the network.
