# Git

The git plugin brings git to Navigator: each file's status and the branch in the panels, and PyCharm's git tools --
the history of a repository with its branches, a window to stage and commit changes, and the branches box. It works on
the repository the active panel is in, and runs the `git` command itself, so it needs git installed and nothing else.

| Command | Key | What it opens |
|---|---|---|
| `Utilities > Plugins > Git > Log` | `Ctrl+Shift+G` | [The Log](#the-log) |
| `Utilities > Plugins > Git > Commit...` | `Alt+Shift+G` | [The Commit window](#the-commit-window) |
| `Utilities > Plugins > Git > Branches...` | `Ctrl+Shift+B` | [Branches](#branches) |

A key another plugin or your own key bindings already use is left free; `Options > Configuration > Key bindings` lists
the windows' keys under *Git log* and *Git commit*. Outside a repository the commands are greyed, and the menu says why.
A file's right-click menu (under *Plugins*) in a panel has *Git: history of this file*, which opens the Log of that file alone.

## The Log

The branches are down the left: *All branches*, the one checked out (*HEAD*), the local ones, the remote ones by remote,
and the tags. `Enter` on one shows its history.

The commits are on the right, newest first, each with the commit graph, the branches and tags at it, its subject,
author, date and short hash. Typing goes to the *Filter* line above them, which keeps the commits whose subject, author
or hash holds every word typed. The Log reads as many commits as `Options > Settings > Git` says (1000 at first).

Under the commits are the one under the cursor (its hash, author, date and whole message) and the files it changed.
`Enter` or `F3` on a file shows it side by side with its version before the commit.

| Key | What it does |
|---|---|
| `Tab`, `Shift+Tab` | Move between the branches, the commits and the files |
| `Enter` | On a branch, show its history; on a commit, go to its files; on a file, show its changes |
| `F3` | The file under the cursor beside its version before the commit |
| `Ctrl+A` | Every branch's history |
| `Ctrl+R` | Read the repository again |
| `Esc` | Close the window |

## The Commit window

The changes in the work tree, under *Conflicts*, *Staged*, *Changes* and *Untracked*, each file with the letter the
panels give it: `M` modified, `A` added, `D` deleted, `R` renamed, `?` untracked, `U` in conflict. A file changed both
in what is staged and after it is listed twice.

| Key | What it does |
|---|---|
| `Space`, `Ins` | Stage the file under the cursor, or unstage it if it is staged; on a group's heading, the whole group. Staging a file in conflict marks it resolved |
| `Gray +`, `Gray -` | Stage every change, unstage everything |
| `Enter`, `F3` | The file beside its other version: a staged file beside HEAD's, the others beside what is staged |
| `F4` | Edit the file |
| `Ctrl+Enter` | Commit |
| `Ctrl+R` | Read the work tree again |

Write the message in the *Message* line, or the whole of it in Navigator's editor with *Message...*: save it there, and
the window takes it back. Tick *Amend* to change the last commit instead of making a new one; an empty message is then
filled with the last commit's. *Commit* is greyed until something is staged and there is a message. *Rollback...* takes
back the changes to the file under the cursor (or to a whole group, on its heading) after asking; files git does not
track are left alone.

The window reads the work tree again whenever Navigator saves a file or finishes copying, moving or erasing.

Other plugins can add ways to write the message to the window's *Git* menu: the assistant plugin's *Suggest message
(Assistant)...* writes one from what is staged.

## Branches

A box of the branches: the one checked out is its title, then *New branch...*, *Checkout tag or revision...*, the
local branches and the remote ones. Choosing a branch opens what can be done to it:

- *Checkout* switches to it. A remote branch is checked out as a new local branch following it.
- *New branch from...* makes a branch starting there and checks it out.
- *Merge into current* merges it into the branch checked out. When the merge stops on conflicts, a box says so: resolve
  them, stage the files in the Commit window and commit.
- *Rename...* renames a local branch.
- *Delete* deletes a local branch after asking. One whose commits are on no other branch is deleted only after a second
  question.

When git refuses (changes in the work tree that a checkout would overwrite, for instance), its own message is shown.
After every change, the panels and the plugin's open windows read the repository again.

## Status in the panels

In a git work tree each file and directory a panel lists ends in a letter, in the colours of `Options > Colors`'
*VCS* entries:

| Letter | Meaning |
|---|---|
| `M` | Modified |
| `A` | Added (staged) |
| `D` | Deleted |
| `R` | Renamed or copied |
| `?` | Untracked |
| `!` | Ignored |
| `U` | Unmerged: a conflict to resolve |

A directory takes the strongest letter of what is changed beneath it (`U`, then `M`, `D`, `R`, `A`, `?`); an ignored
file says nothing of its directory. The panel's title names the branch, with how far it is ahead of and behind its
upstream (`main ↑2↓1`; a detached HEAD shows its commit), and the title's tooltip says the same in words. The branch
gives way before the path would be cut too short to read.

Git is read after each listing, on the plugin's own thread, so a slow `git status` never holds a panel up. With
*Auto refresh panels* on (`Options > File Manager > Setup`), a `git add` or `git commit` made outside Navigator is seen
at once. Only the local disk is read, never an archive or a *Find:* listing.

## Settings

`Options > Settings > Git`:

| Setting | What it does |
|---|---|
| *Commits read at a time* | How many commits the Log reads |
| *Draw the commit graph* | The graph beside the subjects |
| *Open the Log on all branches* | The Log starts on every branch's history, else on the branch checked out |
| *Git status* | Each file's letter and the branch in the panels ([Status in the panels](#status-in-the-panels)) |
