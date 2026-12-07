# The plugin index

The list of reviewed plugins that `nav plugin search`, `nav plugin install ID`, `nav plugin update` and Options >
Plugins > *Catalogue* read. Each entry here names one plugin and where its releases are published (PyPI, or the
author's GitHub releases). The plugin's code stays there; the index records each release's wheel address and
sha256, and the exact dependency wheels it needs for every supported Python version and machine. Navigator downloads
them, checks the hashes and unpacks them, without running pip.

`.github/workflows/plugin-index.yml` builds the index (`tools/plugin_index/build_index.py`) whenever an entry changes
and every night, so new releases are picked up. It signs the index with the release's signing key and publishes it
on `gh-pages`, at <https://navigatorfm.org/plugins/index.json> (with `index.json.asc`), beside the website and the apt
and dnf repositories. Navigator ships the public key, and refuses an index whose signature does not match.

## Adding a plugin

Publish the plugin's wheel first, on PyPI or as an asset of a GitHub release. See *Publishing a plugin* in
[PLUGINS.md](../PLUGINS.md). Then open a pull request adding `plugin-index/entries/<id>.toml`, where `<id>` is the
id in the plugin's `plugin.toml` (see [entries/example.toml.sample](entries/example.toml.sample)):

```toml
source = "pypi:navigator-plugin-<id>"        # or "github:<owner>/<repo>"
maintainers = ["Your Name <you@example.org>"]
reviewed = "1.0.0"                           # the release the index's maintainers read
```

The workflow builds the index for the pull request and prints its report, without signing or publishing anything.
A later release appears in the index only once a pull request raises `reviewed` to it. `reviewed = "*"` lists every
release unread, which is only for plugins Navigator's own maintainers write.

## Reviewing an entry

Before merging, read the plugin's source at the release `reviewed` names. Look for what a plugin should not do:

- network access it does not explain;
- `subprocess` with user data;
- writes outside its own directories (`Plugin.data_dir`, `Plugin.cache_dir`);
- reaching into other plugins.

Then check that the pull request's report has no `left out` line for it.

The build checks every release, whatever the review says:

- the wheel's sha256 matches the one its source states;
- its `plugin.toml` names the entry's id and the release's version;
- it holds a single plugin package;
- its generated `*_nml.py` are current (`navml build --check`);
- it does not require Navigator itself;
- pip can install its dependencies beside Navigator's own requirements, for at least one supported Python version and
  machine. A Python version or machine with no lock is reported, and Navigator there is told no release suits it.

A release that fails is left out, with a line in the report, and the rest of the index is built.

## By hand

```
pip install .                                  # from the repository root: Navigator's metadata, the wheel reader
python tools/plugin_index/build_index.py --entries plugin-index/entries --out build/plugin-index \
    --previous https://navigatorfm.org/plugins/index.json
```
