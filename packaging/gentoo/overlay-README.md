# Navigator's Gentoo overlay

The Gentoo ebuilds of [Navigator](https://navigatorfm.org/), a recreation of the DOS Navigator two-panel file
manager for terminals. They are written in [Navigator's repository](https://github.com/yogsagot/navigator)
(`packaging/gentoo/`) and published here by its release workflow at each release: change them there, not here.

```sh
sudo emerge --ask app-eselect/eselect-repository
sudo eselect repository add navigator-fm git https://github.com/yogsagot/navigator-overlay.git
sudo emaint sync --repo navigator-fm
echo '*/*::navigator-fm ~amd64' | sudo tee /etc/portage/package.accept_keywords/navigator-fm
sudo emerge --ask app-misc/navigator-fm
```

Until the first release ebuild is here, the overlay has only the live one, `navigator-fm-9999`, which has no
keywords, so `~amd64` does not unmask it. Accept it by name as well:

```sh
echo '=app-misc/navigator-fm-9999 **' | sudo tee -a /etc/portage/package.accept_keywords/navigator-fm
```

It holds:

- `app-misc/navigator-fm`: the latest release (from the next one on), and `9999`, built from the repository's
  master branch.
- `dev-python/python-bidi` 0.4.2 and `dev-python/arabic-reshaper`: the two libraries Navigator lays out Hebrew and
  Arabic with, which the Gentoo repository does not have.

Bugs: https://github.com/yogsagot/navigator/issues
