/* The git plugin's windows, dressed as Utilities > Process list is: a dialog's
   frame and lists.  Its colours are the theme's own (its variables), so each
   theme gives them its look; the graph's lanes, the ref labels and the status
   letters take the panels' git colours. */
LogWindow,
LogWindow:active                                     { fg: $dialog-frame-background-fg; bg: $dialog-frame-background-bg; bold: $dialog-frame-background-bold; dim: $dialog-frame-background-dim; italic: $dialog-frame-background-italic; underline: $dialog-frame-background-underline; reverse: $dialog-frame-background-reverse }
LogWindow::title,
LogWindow:active::title                              { fg: $dialog-frame-background-fg; bg: $dialog-frame-background-bg; bold: $dialog-frame-background-bold; dim: $dialog-frame-background-dim; italic: $dialog-frame-background-italic; underline: $dialog-frame-background-underline; reverse: $dialog-frame-background-reverse }
LogWindow::icon                                      { fg: $dialog-frame-icons-fg; bg: $dialog-frame-icons-bg; bold: $dialog-frame-icons-bold; dim: $dialog-frame-icons-dim; italic: $dialog-frame-icons-italic; underline: $dialog-frame-icons-underline; reverse: $dialog-frame-icons-reverse }
CommitWindow,
CommitWindow:active                                  { fg: $dialog-frame-background-fg; bg: $dialog-frame-background-bg; bold: $dialog-frame-background-bold; dim: $dialog-frame-background-dim; italic: $dialog-frame-background-italic; underline: $dialog-frame-background-underline; reverse: $dialog-frame-background-reverse }
CommitWindow::title,
CommitWindow:active::title                           { fg: $dialog-frame-background-fg; bg: $dialog-frame-background-bg; bold: $dialog-frame-background-bold; dim: $dialog-frame-background-dim; italic: $dialog-frame-background-italic; underline: $dialog-frame-background-underline; reverse: $dialog-frame-background-reverse }
CommitWindow::icon                                   { fg: $dialog-frame-icons-fg; bg: $dialog-frame-icons-bg; bold: $dialog-frame-icons-bold; dim: $dialog-frame-icons-dim; italic: $dialog-frame-icons-italic; underline: $dialog-frame-icons-underline; reverse: $dialog-frame-icons-reverse }
LogWindow CommitList                                 { fg: $dialog-list-normal-fg; bg: $dialog-list-normal-bg; bold: $dialog-list-normal-bold; dim: $dialog-list-normal-dim; italic: $dialog-list-normal-italic; underline: $dialog-list-normal-underline; reverse: $dialog-list-normal-reverse }
LogWindow CommitList::row:selected                   { fg: $dialog-list-focused-fg; bg: $dialog-list-focused-bg; bold: $dialog-list-focused-bold; dim: $dialog-list-focused-dim; italic: $dialog-list-focused-italic; underline: $dialog-list-focused-underline; reverse: $dialog-list-focused-reverse }
LogWindow CommitList::divider                        { fg: $dialog-list-divider-fg; bg: $dialog-list-divider-bg; bold: $dialog-list-divider-bold; dim: $dialog-list-divider-dim; italic: $dialog-list-divider-italic; underline: $dialog-list-divider-underline; reverse: $dialog-list-divider-reverse }
LogWindow CommitList::heading                        { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg; bold: $dialog-label-normal-bold; dim: $dialog-label-normal-dim; italic: $dialog-label-normal-italic; underline: $dialog-label-normal-underline; reverse: $dialog-label-normal-reverse }
LogWindow FileList                                   { fg: $dialog-list-normal-fg; bg: $dialog-list-normal-bg; bold: $dialog-list-normal-bold; dim: $dialog-list-normal-dim; italic: $dialog-list-normal-italic; underline: $dialog-list-normal-underline; reverse: $dialog-list-normal-reverse }
LogWindow FileList::row:selected                     { fg: $dialog-list-focused-fg; bg: $dialog-list-focused-bg; bold: $dialog-list-focused-bold; dim: $dialog-list-focused-dim; italic: $dialog-list-focused-italic; underline: $dialog-list-focused-underline; reverse: $dialog-list-focused-reverse }
LogWindow FileList::divider                          { fg: $dialog-list-divider-fg; bg: $dialog-list-divider-bg; bold: $dialog-list-divider-bold; dim: $dialog-list-divider-dim; italic: $dialog-list-divider-italic; underline: $dialog-list-divider-underline; reverse: $dialog-list-divider-reverse }
LogWindow FileList::heading                          { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg; bold: $dialog-label-normal-bold; dim: $dialog-label-normal-dim; italic: $dialog-label-normal-italic; underline: $dialog-label-normal-underline; reverse: $dialog-label-normal-reverse }
CommitWindow FileList                                { fg: $dialog-list-normal-fg; bg: $dialog-list-normal-bg; bold: $dialog-list-normal-bold; dim: $dialog-list-normal-dim; italic: $dialog-list-normal-italic; underline: $dialog-list-normal-underline; reverse: $dialog-list-normal-reverse }
CommitWindow FileList::row:selected                  { fg: $dialog-list-focused-fg; bg: $dialog-list-focused-bg; bold: $dialog-list-focused-bold; dim: $dialog-list-focused-dim; italic: $dialog-list-focused-italic; underline: $dialog-list-focused-underline; reverse: $dialog-list-focused-reverse }
CommitWindow FileList::divider                       { fg: $dialog-list-divider-fg; bg: $dialog-list-divider-bg; bold: $dialog-list-divider-bold; dim: $dialog-list-divider-dim; italic: $dialog-list-divider-italic; underline: $dialog-list-divider-underline; reverse: $dialog-list-divider-reverse }
CommitWindow FileList::heading                       { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg; bold: $dialog-label-normal-bold; dim: $dialog-label-normal-dim; italic: $dialog-label-normal-italic; underline: $dialog-label-normal-underline; reverse: $dialog-label-normal-reverse }
LogWindow BranchTree                                 { fg: $dialog-tree-normal-tree-fg; bg: $dialog-tree-normal-tree-bg; bold: $dialog-tree-normal-tree-bold; dim: $dialog-tree-normal-tree-dim; italic: $dialog-tree-normal-tree-italic; underline: $dialog-tree-normal-tree-underline; reverse: $dialog-tree-normal-tree-reverse }
LogWindow BranchTree::node                           { fg: $dialog-tree-normal-nodes-fg; bg: $dialog-tree-normal-nodes-bg; bold: $dialog-tree-normal-nodes-bold; dim: $dialog-tree-normal-nodes-dim; italic: $dialog-tree-normal-nodes-italic; underline: $dialog-tree-normal-nodes-underline; reverse: $dialog-tree-normal-nodes-reverse }
LogWindow BranchTree::node:selected                  { fg: $dialog-tree-selected-passive-fg; bg: $dialog-tree-selected-passive-bg; bold: $dialog-tree-selected-passive-bold; dim: $dialog-tree-selected-passive-dim; italic: $dialog-tree-selected-passive-italic; underline: $dialog-tree-selected-passive-underline; reverse: $dialog-tree-selected-passive-reverse }
LogWindow BranchTree:focused::node:selected          { fg: $dialog-tree-selected-node-fg; bg: $dialog-tree-selected-node-bg; bold: $dialog-tree-selected-node-bold; dim: $dialog-tree-selected-node-dim; italic: $dialog-tree-selected-node-italic; underline: $dialog-tree-selected-node-underline; reverse: $dialog-tree-selected-node-reverse }
/* A lane each colour, the panels' git letters' foregrounds on the list's ground. */
LogWindow CommitList::graph.lane0                    { fg: $vcs-added-fg; bold: $vcs-added-bold }
LogWindow CommitList::graph.lane1                    { fg: $vcs-modified-fg; bold: $vcs-modified-bold }
LogWindow CommitList::graph.lane2                    { fg: $vcs-renamed-fg; bold: $vcs-renamed-bold }
LogWindow CommitList::graph.lane3                    { fg: $vcs-untracked-fg; bold: $vcs-untracked-bold }
LogWindow CommitList::graph.lane4                    { fg: $vcs-conflict-fg; bold: $vcs-conflict-bold }
LogWindow CommitList::graph.lane5                    { fg: $vcs-deleted-fg; bold: $vcs-deleted-bold }
/* The refs at a commit: the branch checked out, a local one, a remote one, a tag. */
LogWindow CommitList::ref.head                       { fg: $vcs-added-fg; bold: true }
LogWindow CommitList::ref.branch                     { fg: $vcs-modified-fg; bold: true }
LogWindow CommitList::ref.remote                     { fg: $vcs-renamed-fg; bold: true }
LogWindow CommitList::ref.tag                        { fg: $vcs-untracked-fg; bold: true }
/* A status letter as a panel shows it. */
LogWindow FileList::status.modified                  { fg: $vcs-modified-fg; bold: $vcs-modified-bold }
LogWindow FileList::status.added                     { fg: $vcs-added-fg; bold: $vcs-added-bold }
LogWindow FileList::status.deleted                   { fg: $vcs-deleted-fg; bold: $vcs-deleted-bold }
LogWindow FileList::status.renamed                   { fg: $vcs-renamed-fg; bold: $vcs-renamed-bold }
LogWindow FileList::status.untracked                 { fg: $vcs-untracked-fg; bold: $vcs-untracked-bold }
LogWindow FileList::status.ignored                   { fg: $vcs-ignored-fg; bold: $vcs-ignored-bold }
LogWindow FileList::status.conflict                  { fg: $vcs-conflict-fg; bold: $vcs-conflict-bold }
CommitWindow FileList::status.modified               { fg: $vcs-modified-fg; bold: $vcs-modified-bold }
CommitWindow FileList::status.added                  { fg: $vcs-added-fg; bold: $vcs-added-bold }
CommitWindow FileList::status.deleted                { fg: $vcs-deleted-fg; bold: $vcs-deleted-bold }
CommitWindow FileList::status.renamed                { fg: $vcs-renamed-fg; bold: $vcs-renamed-bold }
CommitWindow FileList::status.untracked              { fg: $vcs-untracked-fg; bold: $vcs-untracked-bold }
CommitWindow FileList::status.ignored                { fg: $vcs-ignored-fg; bold: $vcs-ignored-bold }
CommitWindow FileList::status.conflict               { fg: $vcs-conflict-fg; bold: $vcs-conflict-bold }
CommitWindow FileList::group                         { bold: true }
CommitWindow FileList::group:selected                { bold: true }
