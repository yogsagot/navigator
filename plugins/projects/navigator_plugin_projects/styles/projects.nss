/* A project's window (File > Projects, a departure, asked for): its tree in the directory tree's colours,
   without a frame of its own.  Navigator's own until 2026-12-10; navml's TabStrip over the text keeps
   Navigator's colours. */
ProjectTree                                    { fg: $tree-normal-tree-fg; bg: $tree-normal-tree-bg; bold: $tree-normal-tree-bold; dim: $tree-normal-tree-dim; italic: $tree-normal-tree-italic; underline: $tree-normal-tree-underline; reverse: $tree-normal-tree-reverse }
ProjectTree::node                              { fg: $tree-normal-nodes-fg; bg: $tree-normal-nodes-bg; bold: $tree-normal-nodes-bold; dim: $tree-normal-nodes-dim; italic: $tree-normal-nodes-italic; underline: $tree-normal-nodes-underline; reverse: $tree-normal-nodes-reverse }
ProjectTree::node:selected                     { fg: $tree-selected-passive-fg; bg: $tree-selected-passive-bg; bold: $tree-selected-passive-bold; dim: $tree-selected-passive-dim; italic: $tree-selected-passive-italic; underline: $tree-selected-passive-underline; reverse: $tree-selected-passive-reverse }
ProjectTree:focused::node:selected             { fg: $tree-selected-node-fg; bg: $tree-selected-node-bg; bold: $tree-selected-node-bold; dim: $tree-selected-node-dim; italic: $tree-selected-node-italic; underline: $tree-selected-node-underline; reverse: $tree-selected-node-reverse }
