<!-- source: e94529c5565f -->
# TreeView

עץ של צמתים בעלי שם, עם ענפים שנפתחים ונסגרים: `TTreeView` של DOS Navigator. זהו [ListViewer](list-viewer.md) שהשורות שלו הן הצמתים המוצגים, כך שיש לו המסגרת, הסמן, פס הגלילה וגלגלת העכבר של הרשימה; הצמתים הם אובייקטים פשוטים של `TreeNode`, אף פעם לא ווידג'טים, וענף יכול לקרוא את הילדים שלו בפעם הראשונה שהוא נפתח.

![עץ של תיקיות של פרויקט, כש-"widgets" פתוח והסמן על "dialog"](../../en/widgets/shots/tree-view.svg)

## בסימון

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tree_view import TreeView

#: Pick a directory of a project.
FolderDialog(Dialog):
    modal_width: 36
    modal_height: 15
    title: "Choose folder"

    TreeView:
        id: tree
        framed: False
        x: 2
        y: 2
        height: 9
        anchors:
            right: 2
```

העץ עצמו נמסר מ-Python: `root` בסימון פירושו השורש של המסמך, ולכן שורה אינה יכולה לנקוב במאפיין. תנו אותו בחצי הכתוב ביד, אחרי `super().__init__()`, או ממי שפותח את תיבת הדו-שיח (`dialog.tree.root = TreeNode(...)`). Enter על צומת שולח `ChosenEvent`, שמגיע לחצי של Python בתור `on_tree_chosen`:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## ב-Python

<!-- shot: 40x17 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tree_view import TreeNode, TreeView


def example() -> Dialog:
    dialog = Dialog(title="Choose folder", modal_width=36, modal_height=15)
    tree = TreeView(parent=dialog, x=2, y=2, width=32, height=9, framed=False)
    dialog_node = TreeNode("dialog", [TreeNode("button"), TreeNode("list_viewer"), TreeNode("tree_view")])
    tree.root = TreeNode("navml", [
        TreeNode("locales"),
        TreeNode("models"),
        TreeNode("widgets", [dialog_node, TreeNode("layout"), TreeNode("menu")]),
        TreeNode("tests"),
    ], expanded=True)
    tree.select(dialog_node)
    tree.focus()
    return dialog
```

`select(node)` פותח כל ענף מעל צומת ומציב עליו את הסמן; `selected_node` הוא הצומת שמתחת לסמן. ענף מציג `[+]` כשהוא סגור ו-`[-]` כשהוא פתוח.

### קריאת הילדים כשמבקשים

צומת שקיבל `loader` במקום הילדים שלו קורא אותם בפעם הראשונה שהענף שלו נפתח, וכך עץ תיקיות שהשורש שלו ב-`/` נמנע מלקרוא את הדיסק כולו. `probe` עונה על "יש בו בכלל משהו?" בשביל ה-`[+]` בלי לקרוא את כולם; בלעדיו, צומת עם loader מציג `[+]` עד שהוא נפתח ונמצא ריק.

```python
import os
from pathlib import Path

from navml.widgets.dialog.tree_view import TreeNode


def directories(node: TreeNode) -> list[TreeNode]:
    path = Path(node.data)
    return [
        TreeNode(entry.name, loader=directories, data=entry.path)
        for entry in sorted(os.scandir(path), key=lambda entry: entry.name)
        if entry.is_dir(follow_symlinks=False)
    ]


home = TreeNode("~", loader=directories, data=os.path.expanduser("~"), expanded=True)
```

לעץ שהקריאות שלו עלולות להמתין (שרת, נקודת עיגון מתה), הפעילו את `load_in_background` ואת `probe_in_background` בתצוגה: הקריאות עוברות לתהליכון, וענף מוצג פתוח וריק עד שהן מגיעות. אחרי שינוי הצמתים מאחורי גבה של התצוגה (`node.forget()`, `node.set_children(...)`), קראו ל-`tree.refresh()`.

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `root` | `None` | ה-`TreeNode` העליון. השמה של אחר מציגה אותו מלמעלה. |
| `collapsible` | `True` | האם ענפים נפתחים ונסגרים (`[+]`, `[-]`); כשכבוי, העץ כולו מוצג תמיד. |
| `type_to_search` | `True` | האם הקלדה מתחילה את החיפוש המהיר; כשכבוי, רק Ctrl+S מתחיל אותו. |
| `load_in_background` | `False` | האם הילדים של צומת שנפתח נקראים בתהליכון. |
| `probe_in_background` | `False` | האם ה-probe של צומת שלא נפתח רץ בתהליכון. |
| `framed`, `cursor`, `page_keys`, `error` | | כמו של [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` שומר ב-`data` כל מה שהתוכנית תולה עליו; `names()` הוא נתיב השמות מהשורש ועד אליו.

## אירועים ומקשים

| מקש | מה הוא עושה |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | תזוזה, כמו ברשימה |
| Right | פתיחת הענף ומעבר לילד הראשון שלו |
| Left | מעבר לצומת האב |
| Backspace | סגירת הענף של האב, והסמן עובר אליו |
| Space, `+`, `-` | פתיחה או סגירה של הענף שמתחת לסמן |
| `*` | פתיחת כל ענף שכבר נקרא |
| Enter, לחיצה כפולה | שליחת `ChosenEvent(node)` (`on_chosen`, או `on_<id>_chosen` אצל ההורה) |
| Ctrl+S, או הקלדה | החיפוש המהיר: השם הבא שמתחיל כך; `/` נכנס לענף שנמצא, Esc מסיים אותו |

לחיצה על ה-`[+]` של שורה פותחת אותו.

## ראו גם

- [`TreeView` בתיעוד הספרייה](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [תיבות דו-שיח ופקדים](../09-dialogs-and-controls.md)
