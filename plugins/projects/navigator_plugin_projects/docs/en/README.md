# Projects

![A project: its folder's tree on the left, two files in tabs, and the second one's text](shots/project.svg)

*File > Projects > Open...* chooses a folder from a [tree](../trees.md#change-directory) and opens it as a
project: an editor window with the folder's files in a tree on the left and a tab for each open file above the text.
The folder can be on the disk or anywhere a panel reaches, such as an SFTP server, an archive or a container; a file
from another drive is fetched and put back when you save it, as `F4` does there.

| Key or mouse | What it does |
|---|---|
| `Enter` or a double click on a file in the tree | Open it in a tab, or bring its tab forward |
| `Enter` on a directory, `+`, `-` | Open or close the branch |
| `Alt+F1` | Move between the tree and the text |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | The next tab, the one before |
| A click on a tab | Show its file |
| A click on a tab's `×` | Close it; it asks first if the text was changed |
| Dragging a tab | Move it along the strip |
| A right click on a tab | *Close*, *Close all*, *Close all but this* |
| Dragging the line between the tree and the text | Make the tree wider or narrower; a double click puts it back |
| `Ctrl+R`, `Ctrl+H` in the tree | Read the tree again; show or hide dot-files |

Every tab keeps its own cursor, block, markers and undo, and `F2`, find and the *Editor* menu work on the tab shown.
`Ctrl+F2` saves every changed tab. Closing the window asks about each changed file in turn.

*File > Projects > List...* lists the projects opened before, newest first, as the list of files edited before
does (`Space` pins one, `Delete` forgets it). A project opens again as you left it: its tabs, the one shown, each
file's place, the tree's width and its open branches. The last five projects opened are also listed at the end of the *Projects* menu itself, numbered `1` to `5`.
