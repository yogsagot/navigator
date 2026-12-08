---
name: developer-docs
description: The developer documentation in devdocs/ -- the library reference tools/apidoc.py generates from docstrings, `#:` comments and .nml declarations (devdocs/reference/, committed, `--check` in tests/test_apidoc.py), the hand-written programming guides (devdocs/guides/, checked by tests/test_devdocs.py), docstring conventions, and their place on the website (dev/ in tools/website/build.py). Use when adding or changing a public name (it needs a description), writing a guide, or changing how the reference or its site pages are built.
---

# Developer documentation

English only, never in the wheel (`setup.py` packages `navkit*`, `navml*`, `navigator*` and `docs/` alone). Not F1
Help: Help is for users and lives in `docs/`.

```
devdocs/README.md            the front page: guides + reference
devdocs/guides/NN-name.md    hand-written; README.md is their index
devdocs/reference/...        GENERATED: one page per module, README.md per package
```

## The library reference -- `tools/apidoc.py`

- `./venv/bin/python tools/apidoc.py` rewrites `devdocs/reference/`; `--check` exits 1 when a page is stale **or**
  a public name has no description (a test runs it); `--missing [PREFIX]` lists them as `path:line: kind name`.
- **After changing any docstring, `#:` comment or `.nml` declaration of a documented module, regenerate** -- the
  test fails otherwise, as `navml build --check` does for markup.
- Reads with `ast` and `navml.parser`, never imports: covers `navkit`, `navml`, `navigator`,
  `plugins/git/navigator_plugin_git` and `tools/` (`SOURCES`; tests, locales, assets, styles skipped).
- **Public** = no leading underscore, and in `__all__` where a module has one. Every public module, class,
  function, method and property needs a docstring; every markup `property`, `style_property`, `alias` and model
  `field` a `#:` comment. Attributes and data are listed, described or not. A private name is listed only when
  described.
- An undocumented override shows the docstring of what it overrides in a base class the reference knows (also a
  base's `#:`-described attribute a property replaces) -- so describe the base method, not twenty overrides.
  A `Mixin`'s methods are not overrides of the widget's base (the mixin derives from `Mixin` only).
- A component's page merges both halves: the markup's declarations, children with ids, `keys:`, `commands:` and
  handlers, then the Python methods. A split class's page lists its mixins' methods in a table.
- Docstring markup: Sphinx roles (`:class:`, `:meth:`, `:func:`, `:mod:`, `:data:`, `:attr:`, `~` shortens) become
  links when they resolve (exact, class/module-relative, the module's imports, then a unique tail match), else
  code; ``` ``x`` ``` becomes code; a paragraph ending `::` and an indented block after a blank line become code.
- Anchors are GitHub's heading slugs (`slug` in `navigator/lib/viewer/layout.py`): `### \`Widget.add()\`` is
  `#widgetadd`. Links into the reference from guides use them and break if a name moves -- the guide test says so.

## Docstring conventions

One or two sentences in the house voice: what it does or is, not how. Properties a noun phrase ("The ..."),
predicates "Whether ...", parameters in *italics*, code in double backticks, real names in roles. A contract worth
stating (blocks, runs on a thread, raises) gets its sentence.

## The guides -- `devdocs/guides/`

- Human readers: a heading, a few sentences, then code. No rationale essays, no skill jargon.
- `tests/test_devdocs.py`: every ` ```python ` block compiles, every ` ```nml ` block parses (a whole document),
  links land on pages and anchors, and a python block with `<!-- test -->` on the line above **runs** in-process
  (fresh namespace, cwd a temp dir; headless with `navigator.testing`).
- A guide is numbered for reading order and listed in `guides/README.md`; the site's tree reads its title from the
  `#` heading.

## On the website

`tools/website/build.py` writes `devdocs/` under `dev/` (English, `Page.dev`): `dev/guides/...`,
`dev/reference/...`, with its own tree (`dev_tree_html`: guides always listed, the reference opened down to the
current package) and *Guides*/*Reference* in the menu bar of every page. A link out of `devdocs/` (`../PLUGINS.md`)
becomes a GitHub URL; ` ```nml `/` ```nss ` blocks use Navigator's own lexers (`OWN_LEXERS`). `site.yml` rebuilds on
a change under `devdocs/`.
