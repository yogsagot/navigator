# The Navigator plugin index (template)

This directory is the template for the **plugin index repository**: a separate git repository whose CI builds
`index.json`, the list of reviewed plugins Navigator's `nav plugin search`, `nav plugin install ID` and
`nav plugin update` read. The wheels stay where their authors publish them (PyPI, GitHub releases); the index names
each by address and sha256, and locks the dependency wheels each needs for every supported Python version and machine.
Navigator downloads, checks the hashes and unpacks, without running pip.

The index lives outside Navigator's repository because it changes on a different rhythm: an entry is merged whenever a
plugin is reviewed, and the nightly build picks up new releases.

## Setting it up

1. Create the repository (`navigator-plugins`, beside `navigator`) and copy into it:
   - `build_index.py`;
   - `entries/`;
   - `workflows/build.yml`, as `.github/workflows/build.yml`;
   - this README.
2. In its settings, turn on **Pages**, with **GitHub Actions** as the source. The index is then published at
   `https://<owner>.github.io/navigator-plugins/index.json`, which is the first of Navigator's `DEFAULT_INDEXES`
   (`navigator/lib/plugins/index.py`). Change that constant if the owner or name differs.
3. **Signing**, so Navigator can tell the index has not been tampered with:
   - make a key used only for this (`gpg --quick-gen-key "Navigator plugin index" ed25519 sign never`);
   - store the secret key in the repository secret `INDEX_GPG_PRIVATE_KEY`, exported without a passphrase for the
     same reason as the release key's (see Navigator's `release-packaging` skill);
   - put its long id in the repository variable `INDEX_GPG_KEY_ID`;
   - commit the **public** key to Navigator as `navigator/assets/plugin-index-key.asc` (`gpg --armor --export ID`).

   From that release on, Navigator refuses an index whose signature does not match. Before it, and wherever `gpg` is
   not installed, it says that the index is unverified and relies on HTTPS and the sha256 pins.
4. Optionally, copy `index.json` and `index.json.asc` into navigatorfm.org's site under `plugins/` from the site
   workflow. That address is the second in `DEFAULT_INDEXES`; it is a mirror, never the only copy.

## Adding a plugin

A plugin's author opens a pull request adding `entries/<id>.toml` (see `entries/example.toml.sample`). The workflow
builds the index for the pull request and prints its report, without publishing anything. A maintainer of the index
then:

- reads the plugin's source at the release named by `reviewed`. Look for what a plugin should not do: network access
  it does not explain, `subprocess` with user data, writes outside its own directories (`Plugin.data_dir`,
  `cache_dir`), reaching into other plugins;
- checks that the report has no `left out` line for it;
- merges.

A later release appears in the index only when a pull request raises `reviewed`. `reviewed = "*"` lists every release
unread, which is only for plugins the index's own maintainers write.

What the build checks of every release, whatever the review says:

- the wheel's sha256 matches the one its source states;
- its `plugin.toml` names the entry's id and the release's version;
- it holds a single plugin package;
- its generated `*_nml.py` are current (`navml build --check`);
- it does not require Navigator itself;
- pip can install its dependencies beside Navigator's own requirements, for at least one supported Python version and
  machine. A Python version or machine with no lock is reported, and Navigator on it is told there is no release for
  it.

Running it by hand:

```
python -m pip install navigator-fm
python build_index.py --entries entries --out build --previous https://<owner>.github.io/navigator-plugins/index.json
```
