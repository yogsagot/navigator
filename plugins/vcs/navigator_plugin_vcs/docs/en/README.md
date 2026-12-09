# Version control

The version control plugin marks files in the panels for Mercurial, Subversion and Jujutsu working copies, the way
the git plugin marks them for git. In a directory of a working copy each changed entry gets a letter after its name, in
the *VCS* colours of `Options > Colors`:

| Letter | Meaning |
|---|---|
| `M` | Modified |
| `A` | Added |
| `D` | Deleted, or missing from the disk |
| `R` | Renamed, or replaced |
| `U` | In conflict |
| `?` | Not tracked (Mercurial and Subversion; Jujutsu tracks every file) |
| `!` | Ignored, when that is asked for in the settings |

A directory takes the strongest letter of what has changed beneath it, so you can follow a change down from the top.

The letters are read by running `hg status`, `svn status` or `jj diff --summary` in the background when the panel
reads its directory: the panel does not wait for them, and they appear a moment later. They are read again whenever the
panel is (`Ctrl+R`, after a copy, when a file is saved). Nothing is written to the working copy, and nothing is asked of
a server: Subversion's status is the working copy's alone. Jujutsu records the working copy's changes first, as every
`jj` command does.

The command for each kind must be installed (`hg`, `svn`, `jj`); without it, that kind's working copies simply show
no letters.

## Jujutsu and git together

A Jujutsu repository made with `jj git init --colocate` is a git one too, and the git plugin's letters show
there. The plugin leaves such a repository to git unless *colocated_jj* is set, when Jujutsu's letter is shown as well,
to the left of git's.

## Settings

In `navigator.ini`, under `[plugin_vcs]`:

| Setting | What it does |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Each kind on or off (all on at first) |
| `colocated_jj` | Jujutsu's letters in a repository that is also git's (off at first) |
| `show_ignored` | Mark ignored files with `!` (off at first: it is slower in large working copies) |
