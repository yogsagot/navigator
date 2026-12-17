---
name: developer-docs
description: The developer documentation in devdocs/ -- the library reference tools/apidoc.py generates from docstrings, `#:` comments and .nml declarations (devdocs/reference/, committed, `--check` in tests/test_apidoc.py), the hand-written programming guides (devdocs/guides/, checked by tests/test_devdocs.py), docstring conventions, and their place on the website (dev/ in tools/website/build.py). Use when adding or changing a public name (it needs a description), writing a guide, or changing how the reference or its site pages are built.
---

# Developer documentation

The guides are translated into every interface language, the reference is English only; neither is in the wheel (`setup.py` packages `navkit*`, `navml*`, `navigator*` and `docs/` alone). Not F1
Help: Help is for users and lives in `docs/`.

```
devdocs/README.md            the front page: guides + reference
devdocs/guides/en/NN-name.md hand-written English; README.md is their index
devdocs/guides/CODE/...      translations: same file names, prose only
devdocs/reference/...        GENERATED: one page per module, README.md per package
```

## The library reference -- `tools/apidoc.py`

- `./venv/bin/python tools/apidoc.py` rewrites `devdocs/reference/`; `--check` exits 1 when a page is stale **or**
  a public name has no description (a test runs it); `--missing [PREFIX]` lists them as `path:line: kind name`.
- **After changing any docstring, `#:` comment or `.nml` declaration of a documented module, regenerate** -- the
  test fails otherwise, as `navml build --check` does for markup.
- Reads with `ast` and `navml.parser`, never imports: covers `navkit`, `navml`, `navigator` and
  `tools/` (`SOURCES`; tests, locales, assets, styles skipped). Plugins are not in it: their manuals are on their
  site pages, and an API one plugin offers others is described in its module's docstring and `PLUGINS.md`.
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

## The widget showroom -- `devdocs/guides/en/widgets/` (2026-12-14)

- One page per shared widget (navml and navkit; Navigator's own left out), indexed by category in its
  `README.md`, linked from the guides' index and `devdocs/README.md`. Translated like the guides into
  `guides/CODE/widgets/` (`tools/guides.py` walks it: `pages()`, `english_of()`; `stamp CODE widgets/NAME.md`);
  a translation's pictures are English's, and `sync` repoints `shots/NAME.svg` to `../../en/widgets/shots/`.
  The site builds every language's showroom (`widget_pages(language)`, in English's index order, English standing
  in), the guides' last row in its tree.
- Every page has the same headings: the picture `![...](shots/NAME.svg)`, *In markup* (an `nml` document,
  usually a small `Dialog` holding the widget), *In Python* (the block marked `<!-- shot: WxH -->` defining
  `example()`), *Properties*, *Events and keys*/*Keys* where it has some, *See also*.
- **The markup is built, not only parsed**: `test_a_widget_pages_markup_builds` generates each `nml` block
  (`parse` -> `resolve` -> `generate`), runs it and instantiates every component it declares -- so only real
  imports (no `myapp.commands`). `test_a_widget_page_has_its_picture` wants the marker and the picture link.
- **`tools/widget_shots.py`** paints the marked block's `example()` in a bare navkit `Application` with
  Navigator's default scheme over DN's `░` desktop: a `Modal` executed and cropped to it with its shadow, a `Window`
  on a `Desktop`, anything else on the root (attached with `add()`: assigning `.parent` attaches nothing), the
  whole W×H. A widget's default height is 0 -- an example says `height=1` for a bar. Interaction a picture needs
  (a menu pulled down) is `tools/widget_stages/NAME.py`'s `async def stage(app, widget)`, one file a page so
  writers never share one. Items with no command are greyed by design: the examples give them commands, and a
  stage may set `app.command_enabled` to answer True. `--check` in `tests/test_widget_shots.py`.

## Translations -- `tools/guides.py`

- A translated page's **code blocks are English's, byte for byte**; only prose, headings and link captions are
  translated (identifiers, API names and `tr()` keys stay English). Headings one for one with English.
- First line `<!-- source: HASH -->`: the English page it follows (`guides.source_hash`). `guides.py status`
  lists missing / stale / current per language; stale is never a test failure.
- **After editing an English guide**: `guides.py sync` (copies the code blocks into every translation by
  position), then `status` shows which prose is now stale. After translating a page: `guides.py anchors CODE`
  (a translator writes English anchors; links into the reference keep them), then `guides.py stamp CODE [PAGE]`.
- The test checks each translation: English page exists, `source` line, identical code blocks, as many headings,
  links land. Run-marked blocks run once, in English.
- The translation batch reuses Help's rules and glossaries (`~/.claude/plans/help-docs-tools/`).

## On the website

`tools/website/build.py` writes `devdocs/` under `dev/` (`Page.dev`): `dev/guides/CODE/...` for every language
built (`guide_pages`: the translation, else English with the `untranslated` note; `outdated` note when stale; an
English anchor into a translated page is mapped by `guide_anchor`), `dev/reference/...` once, in English. Its own
tree (`dev_tree_html`: the language's guides, the reference opened down to the current package), and
*Guides*/*Reference* in every page's menu bar, to the page's language. `Language` carries `guides`, `reference`,
`developers`, `programming_guides`, `library_reference` and `outdated` (English defaults, filled per language). A link out of `devdocs/` (`../PLUGINS.md`)
becomes a GitHub URL; ` ```nml `/` ```nss ` blocks use Navigator's own lexers (`OWN_LEXERS`). `site.yml` rebuilds on
a change under `devdocs/`.
