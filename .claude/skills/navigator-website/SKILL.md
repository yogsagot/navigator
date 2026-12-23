---
name: navigator-website
description: Navigator's website -- tools/website/build.py turning Help's Markdown (docs/CODE/*.md, the F1 pages) into a static HTML site in Navigator's look (the VGA font, double frames, a file panel's tree for the contents, the Help window's colours, the menu bar and key bar), palette.css generated from default.nss, the site's own pages (tools/website/pages/: the front page and Install), the theme gallery and a page a theme painted at build (theme_pages.py), relative links so one build serves navigatorfm.org and yogsagot.github.io/navigator/, --base-url, --check, and the release workflow publishing it on gh-pages beside the apt/dnf repositories. Use when changing the site's look, its generator, its own pages, or how it is published.
---

## Plugins' manuals (2026-12-10)

`help_pages()` also builds every `plugins/*/navigator_plugin_*/docs/CODE/*.md` (`plugin_docs()`), written to
`DIR/plugin-ID/` (`DIR` is the language's directory: its code kebab-cased by
`theme_pages.site_directory`, `zh-tw` and `fa-af` for `zh_TW` and `fa_AF` since 2026-12-22, the guides' under `dev/guides/` too;
`RETIRED_NAMES` keeps the old ones among `--own-names` so a publish clears them) -- kebab-case, as every URL is, though F1's topic for it is `plugin_ID/README.md` (an identifier,
not a URL; renamed 2026-12-22, and the plugins' `Homepage` points there); English stands in where a
plugin has no translation (`fallback`). A plugin page's pictures go beside it (`Page.docs`/`Page.prefix` in
`rewrite`); its `../page.md` links reach Help's own pages, as they do in F1. `contents_of()` appends a group of them
(`plugin_contents()`, by title), captioned as the contents page names `plugins.md`. `--check` covers them: a broken
anchor in a plugin's translated manual fails the site.


# The website

**Help's pages are the site.** `tools/website/build.py` renders every page under `docs/CODE/` (every language in
`LANGUAGES`, a missing translation standing in English with a note, as Help falls back) into a plain static site: no framework, no
dependency beyond Navigator's own run-time ones (`markdown-it-py`, `pygments`) and Navigator itself.

```
./venv/bin/python tools/website/build.py                      # into build/site/ (gitignored)
./venv/bin/python tools/website/build.py --base-url https://navigatorfm.org/   # + canonical links, sitemap.xml
./venv/bin/python tools/website/build.py --language he        # one language (English always comes along)
./venv/bin/python tools/website/build.py --check              # build in a temp dir; exit 1 on a broken link
./venv/bin/python -m http.server -d build/site                # look at it
```

`tests/test_website.py` builds English and Hebrew and runs the same check (with `devdocs/`, about 20 seconds).

## Files

- `build.py` -- the generator. `template.html` -- every page's frame (`string.Template`, so a literal `$` in it is
  `$$`). `static/site.css`, `static/site.js` (the key bar's F1-F4 and F9, and the Font menu),
  `static/fonts/` -- *PxPlus IBM VGA 8x16* (int10h.org, **CC BY-SA 4.0**: every page's footer credits it, and
  must keep doing so). The key bar's **8** links the page's Markdown on GitHub
  (`blob/master/` + `Page.source`: the English file where English stands in), captioned with the catalogues' *Source
  code* (`Language.source`); F8 because F5 must stay the browser's reload.
- `pages/index.md` (the front page, `/`) and `pages/install.md` (`/install/`): the site's own pages, in English.
  Their links and pictures are written **from the site's root** (`/en/index.html`, `/docs/screenshot.svg`) and
  made relative at build; `{{languages}}` is replaced by the list of the manual's built languages.
  `install.md` replaced `packaging/linux/repo/index.html`, the repository's old one-page front.
- `devdocs/` (the programming guides and the generated library reference) is built under `dev/`, English only,
  with its own tree (`dev_pages`, `dev_out`, `dev_children`, `dev_tree_html`) and *Guides*/*Reference* in every
  page's menu bar; its links leaving `devdocs/` become GitHub URLs. The ~900 reference pages make the build take
  about 20 s. The `developer-docs` skill has the rest.
- The **widget showroom** (`devdocs/guides/CODE/widgets/`) is built in every language under
  `dev/guides/CODE/widgets/` (`widget_pages(language)`, in English's index order, English standing in) and is the
  guides' last row in the language's tree (`dev_tree_html(..., widgets)`), opened to its pages on one of them, grouped under the index's `##` sections in that language (`widget_groups`, a collapsible `group_row` each, as Help's groups); the reference's packages are branches too (`package_row`): only the current page's package and those above it are written out (every package's modules on every page would be hundreds of rows a page), each with a `[-]` button beside its link, and a row names all its open packages in `data-in`, outer first, so it shows only while every one is open; a closed package's `[+]` is part of its link, which opens it; its pictures are inlined
  as Help's are.

## Rules

- **A page's body lives only until it is written.** `build()` renders a language's Help, guides and showroom
  just before writing them, and `write_page` empties `page.body` afterwards; trees read only the current page's
  sections. Rendering everything first and keeping it peaked at 2.35 GB, and the server's build was OOM-killed
  (2026-12-16); now about 90 MB. Anything needing another page's body later has to keep what it needs (as
  `title`/`anchors` are kept), not the body.
- **Every link the site writes is relative.** One build is served at navigatorfm.org's root and under
  `/navigator/` on GitHub Pages; an absolute path would work on one and not the other. `--base-url` only names the
  canonical address (`<link rel=canonical>`, `hreflang` alternates, `sitemap.xml`, `robots.txt`); both hosts build
  with `https://navigatorfm.org/`, so GitHub's copy reads as the mirror. The one exception is `404.html`, which is
  served at whatever address was missing: its links are the base URL's.
- **One cell sets every size.** `--cell` (`site.css`) is the text's size and grows with the window (`clamp`: 15px
  on a laptop, about 30px on a 4K screen); `rem`, `ch`, the frame lines (`--line`, a sixteenth of a cell;
  `--double`), the shadows and the desktop's dots follow it, and a screenshot is drawn at its painted width times
  `cell / 16` (`style="--w: WIDTH"` on its `<svg>`), so its letters stay the size of the page's. Nothing is sized in
  fixed pixels.
- **Two fonts, the visitor's choice.** The menu bar's *Font* menu switches between the system's monospace and the
  bundled *PxPlus IBM VGA 8x16*: a class on `<html>` (`system`/`vga`) that `site.css` reads, kept in
  `localStorage` (`navigator-font`) and put back by an inline script in `<head>` before the first paint. The menu
  is `hidden` until `site.js` shows it, doing nothing without a script. `--font` only picks what a first visit
  shows. The VGA font is copied into every build (the browser fetches it only when chosen) and credited in every
  footer (CC BY-SA 4.0). With it the cell is 16px, or 32px from 2400px wide: the bitmap is sharp only at whole
  multiples.
- **Screenshots are inline SVG** (`inline_svg`), not `<img>`: an image's SVG is a sealed document the page's CSS
  cannot reach and which may not load the page's web font, and the Font menu must change the screens too.
  `site.css` gives their `<g font-family>` the page's `--font` (and 20px under `vga`, where the 8x16 glyph fills
  `tools/screenshot.py`'s 10x20 cell so box lines join); `textLength` keeps every word on its cells whatever the
  font. Each is `role="img"` with the alt text as `aria-label` and `<title>`. So no `shots/` is copied; a page
  weighs its pictures (Settings is 1.3 MB, about 100 KB gzipped: serve with compression).
- **The favicon is drawn in `tools/website/favicon.py`**, a 16 x 16 grid in the default scheme's VGA colours
  (menu bar, two framed panels with the cursor bar, key bar; the application's icon blurs at 16 pixels), which
  writes `static/favicon.svg`, `favicon.ico` (PNGs at 16/32/48) and `apple-touch-icon.png` (180) -- committed,
  with PNG and ICO bytes made by `zlib`/`struct` so they are identical everywhere. Edit the grid and run it;
  `--check` exits 1 when a file is stale (a test runs it). The build copies `FAVICONS` to `assets/` and the ICO to
  the root too (in `OWN_NAMES`), and `template.html` and the 404 page link them.
- **The palette is read, never copied.** `assets/palette.css` is written at each build from
  `navigator/styles/themes/default.nss`: every `$name` whose value is a colour becomes `--name`, a colour name
  meaning `VGA_PALETTE`'s RGB as the screenshots paint it. `site.css` uses only those variables, in the roles
  Navigator gives them: `$desktop-*` the background, `$bar-*` the menu bar, key bar and menus, the file panel's
  (`$panel-*`, `$active-frame-*`, `$active-title-*`, `$tree-*`, `$cursor-*`, `$directory-*`, `$column-title-*`) the
  contents tree, `$help-*` the page as F1 paints it, the editor's (`$editor-*`, `$keyword-*`) a code block.
- **Anchors are Help's.** Headings get `navigator.lib.viewer.layout.slug` (GitHub's), and `--check` compares each
  page's set with `navigator.lib.viewer.markdown.render(...).anchors`, so a link `x.md#slug` that works in F1 works
  on the site. The page's `#` heading becomes the window's caption, not part of the body.
- **The Markdown is Help's subset** (the `navigator-help` skill): CommonMark, tables, strikethrough, no raw HTML
  (`html=False`; `<!-- -->` stripped first). Inline code that reads as a key (`` `Ctrl+O` ``, `KEY`) is a `<kbd>`.
- **The tree is the contents page's last section**, read per language (`contents_of`): a paragraph is a group, the
  list after it its pages, a list without one pages of no group; the current page is shown open to its `##`
  sections. A group is a collapsible `[+]`/`[-]` branch (`group_row`, shared with the showroom's groups): a
  `button.toggle[data-group]` whose rows carry `data-in`, all open in the HTML so the tree is whole without a
  script, `site.js` closing every group but the current page's (all of them on the contents page itself). Connectors are written into each row, as `DirectoryTree` draws them; on a right-to-left page they are
  mirrored (`├└` to `┤┘`). Pictures never mirror.
- **`build.py` empties only a directory it made** (it carries `.navigator-site`) and **never writes `deb`, `rpm`,
  the keyring files or `.nojekyll`** (`RESERVED`), which gh-pages keeps for the repositories.

## Themes (2026-12-14)

`tools/website/theme_pages.py` writes, in every language built, `CODE/themes/index.html`, a gallery of the README's
desktop (scene `desktop`) in every shipped theme, and `CODE/themes/NAME/index.html` a theme, each of `SCENES`
(desktop, detailed panel, File menu, editor, viewer, copy, compare files) under a heading. Linked from every page's
menu bar (`Language.themes`, translated in each row, also the gallery's title) and the front page
(`/en/themes/`); hreflang alternates between the languages.

- **Every screen painted at every build, in its theme and its language, never committed**: `paint_all` runs
  `tools/screenshot.py`'s `paint(scene, theme, language_code=)`/`as_svg()` in spawned worker processes (a paint
  changes the working directory, the environment, `SETTINGS` and the language -- English is always named, since a
  worker painted another before), one a processor and no more than the free memory holds at about 150 MB each
  (`default_jobs`; `--jobs N` overrides), into a temporary directory; the pages inline them (`inline_svg`). 175 screens a language, about 17 a second on 12
  processors: some 11 minutes for all 63 languages, and more on CI's 4 (and `site.yml` builds twice: `--check`,
  then the publish). Three a processor (the first rule) pegged
  every core and was slower, 6.8 s to 5.0 s for a sample (2026-12-16). About 10 MB of HTML a language. Committed, they would be hundreds of MB in git, and stale at
  every release (the About box shows the version).
- **The pictures are cached between builds** (2026-12-14, after the server's first build ran for hours at under
  two screens a second): `--shot-cache DIR`, by default `$XDG_CACHE_HOME/navigator-site/theme-shots`, one file a
  screen named `CODE--THEME--SCENE--FINGERPRINT.svg`. `fingerprint` hashes Navigator's version, the theme's sheet,
  the scene and `tools/screenshot.py`: only those repaint a screen, so between releases a picture may lag a code or
  translation change -- `--repaint` paints all anew, `--no-shot-cache` keeps none. Painted as `.part` and moved in
  whole; the stale versions of the screens a build used are deleted, other languages' left alone. `build()` itself
  caches nothing unless given `shot_cache` (the tests paint afresh). `site.yml` and `release.yml` keep the directory
  with `actions/cache`, keyed by the same inputs.
- **Nothing big goes to `/tmp`**, often a small tmpfs (the server's is 478 MB; the uncached pictures, some 550 MB,
  filled it at screen 10,000 with `ENOSPC` while `df /` showed 13 GB free): the pictures' scratch directory is made
  beside `--out`, `--check`'s whole site under `build/`. Each paint's own small directory (`screenshot.paint`) still
  is in `/tmp`, removed after it.
- **The text is translated in `tools/website/locales/CODE.toml`**, English the key (no `en.toml`): `CAPTIONS`, the
  scenes' and the groups' captions, and each theme's title, blurb and notes as its sheet's header gives them.
  `python tools/website/theme_pages.py missing CODE` prints what a catalogue lacks as TOML; `check [CODE...]` exits
  1 on a gap, a stale key or other placeholders, and `tests/test_website.py` runs it over `LANGUAGES` -- so a
  regenerated theme header (themegen, palconv) or a new caption needs every catalogue. A missing string falls back to
  English. `` `code` `` and `*emphasis*` in a string are marked up (`markup`); `{link}` is Help's
  `customizing.md` in that language.
- **Only the shipped themes** (`navigator/styles/themes/*.nss`), never the user's own `themes/` that `theme_names()`
  adds. Order: `default`, DN's `.PAL` conversions (header says `palconv.py`), the modern ones. Title, blurb and
  credits come from the sheet's header comment (`describe`: `Title -- blurb`, then the paragraphs before
  `Generated by` -- the modern themes' licence credits, which must stay shown).
- **A theme's page wears its theme**: `assets/palette-NAME.css` is `palette_css(sheet)`, and `write_page(palette=)`
  puts it in the template's `${assets}${palette}`. The gallery keeps `palette.css`. `Page.theme` marks these pages
  (not Markdown: `check` compares no Help anchors for them).
- `--theme NAME` (repeatable) builds a subset, `--no-themes` none (the menu bar's and front page's links then fail
  `--check`); `tests/test_website.py` builds `default` and `nord`, in English and Hebrew.

## Publishing

- **GitHub Pages**: `release.yml`'s `publish-repo` job (step *Website and keys*) removes the site's own top-level
  names from the restored `gh-pages` tree, builds into `build/site`, and copies it over: `deb/`, `rpm/` and the keys
  stay as the repository scripts left them (`release-packaging`). So github.io carries the manual of the last
  release.
- **Without a release**: `.github/workflows/site.yml` (*Website*) runs by hand from the Actions tab, and on a push
  to master that changes `docs/`, `tools/website/`, `navigator/styles/themes/`, `tools/screenshot.py` or the slug function -- so github.io can show
  docs a release has not shipped yet. It runs `--check`, refuses while a release runs, then
  `tools/website/publish-gh-pages.sh`: **builds the site first**, then restores the published tree, replaces only
  the site's names, refuses if any other file changed, commits one parentless commit (as the release does) and pushes
  it with `--force-with-lease` on the commit it read, so a release or plugin index publishing meanwhile wins. When the
  lease refused because gh-pages moved (`ls-remote` no longer the commit read), the script repeats restore-to-push
  over what landed, the build kept, up to `ATTEMPTS` (5) times with 10/20/30... s pauses, then exits **75**. Any other
  failure is status 1 and is not retried; each attempt runs in a subshell with `-e`, since a function called as
  `f && ...` runs with errexit off. **Never build inside the lease's window**: until 2026-12-18 the script read
  gh-pages and then built (some 5 minutes), and a burst of pushes to master each published a plugin index
  (seconds) during every build, so all three of the workflow's whole-script retries were refused and nothing
  was published (2026-12-09 the first race, between one push's index and site). `tests/test_publish_gh_pages.py`
  lands a commit just before the first push through a `git` shim and a stub `PYTHON`, and checks one build.
  **Not release.yml's concurrency group**: GitHub cancels a pending run when another queues in the same
  group, which could drop a queued release. The script works on a temporary directory with its own index, never
  the checkout's; tried against a local bare repository (packages kept, stale pages gone, stale lease refused,
  first publish).
- **The site's names are `OWN_NAMES`** (`build.py --own-names`): the front page, `install/`, `assets/`, `docs/`,
  a directory for each language in `LANGUAGES`, `sitemap.xml`, `robots.txt` and the marker. Both the release step
  and `publish-gh-pages.sh` ask for them. They were once a list written into each, so the first site run after
  German was added (47084268890) took `de/` for the repositories' and refused to publish. **A new language needs
  only its `Language(...)` row.**
- **navigatorfm.org**: the user's own deploy script runs the same build and uploads `build/site/`.
- The pictures, inlined, are most of the weight (about 6 MB of SVG a language, compressed well by gzip).
