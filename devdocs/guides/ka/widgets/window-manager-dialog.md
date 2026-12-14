<!-- source: 52603f794f43 -->
# WindowManagerDialog

*ფანჯარა > სია* (Alt+0): DOS Navigator-ის *ფანჯრების მმართველი*. ის [Desktop](desktop.md)-ის ფანჯრებს ჩამოთვლის, ზედას პირველად, [WindowList](window-list.md)-ში; OK კურსორის ქვეშ მყოფი ფანჯრით პასუხობს, დახურვა ამ ფანჯარას ხურავს და დიალოგი ღია რჩება, სანამ რომელიმე ფანჯარა დარჩა.

![Windows Manager, რომელიც სამ ფანჯარას ჩამოთვლის](../../en/widgets/shots/window-manager-dialog.svg)

სამუშაო მაგიდა მას თავად ხსნის ბრძანებისთვის `WindowManager` (Alt+0, Win+0) და არჩეულ ფანჯარას წინ წამოწევს, ამიტომ აპლიკაციას, ჩვეულებრივ, ღილაკის გარდა არაფერი სჭირდება.

## მარკირებაში

დოკუმენტი მისგან მემკვიდრეობს, რომ შეცვალოს, რას ამბობს ის ან ცნობარის რომელ გვერდს ითხოვს მისი ღილაკი ცნობარი; ხელით დაწერილ ნახევარში სიაა `windows`, ღილაკები კი `pick`, `shut`, `abandon` და `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Python-ში

<!-- shot: 74x17 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.window_manager import WindowManagerDialog


def example() -> WindowManagerDialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    return WindowManagerDialog(desktop)
```

გაუშვით ის ნებისმიერი დიალოგის მსგავსად, ამოცანიდან, რომელსაც დამმუშავებელი იწყებს, არასოდეს დამმუშავებლის შიგნით მოლოდინით (await):

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## თვისებები

| სახელი | რა არის |
|---|---|
| `desktop` | სამუშაო მაგიდა, რომლის ფანჯრებიც ჩამოითვლება; კონსტრუქტორის არგუმენტი. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | სამუშაო მაგიდის ხილული ფანჯრების თავიდან ჩამოთვლა, ზედა პირველად. |
| `accept()` | კურსორის ქვეშ მყოფი ფანჯარა: დიალოგის პასუხი. |
| `close_selected()` | კურსორის ქვეშ მყოფი ფანჯრის დახურვა, საჭიროების შემთხვევაში წინასწარი შეკითხვით. |

ეს არის 70-ზე 14 [Dialog](dialog.md), ყოველი მართკუთხედი ორიგინალისაა. დახურვა ნაცრისფერია, სანამ კურსორის ქვეშ მყოფი ფანჯარა `closable` არ არის, და დიალოგი იხურება, როცა ბოლო ფანჯარა იხურება.

## ღილაკები

| ღილაკი | რას აკეთებს |
|---|---|
| Enter, Alt+K | პასუხი კურსორის ქვეშ მყოფი ფანჯრით |
| Alt+L | ამ ფანჯრის დახურვა |
| 1 .. 9 | პასუხი ამ ნომრის მქონე ფანჯრით |
| Esc | გაუქმება |
| Alt+H | ცნობარი: აპლიკაციის ბრძანება `Help` |

## იხილეთ აგრეთვე

- [`WindowManagerDialog` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [ფანჯრები და მენიუები](../10-windows-and-menus.md)
