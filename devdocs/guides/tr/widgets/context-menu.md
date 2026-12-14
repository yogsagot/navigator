<!-- source: cb0792a55b81 -->
# ContextMenu

Bir widget'ın kendi menüsü, kullanıcının onu gösterdiği yerde açılır: sağ tıklama, Menu tuşu ya da Shift+F10. Bir sapma: DOS Navigator'da ve Turbo Vision'da böyle bir şey yoktu. İki parçadan oluşur: `ContextMenu`, ait olduğu widget'ın alt öğesi olarak bildirilen ve menü çubuğuna hiç katılmayan bir [SubMenu](menu-bar.md#submenu-menuitem-ve-menuline); ve `ContextMenuHost`, onu bir [PopupMenu](popup-menu.md) içinde açan ve seçilen komutu ev sahibinden çalıştıran mixin.

![Bir penceredeki liste, bir satırın üzerinde açık bağlam menüsüyle](../../en/widgets/shots/context-menu.svg)

## İşaretleme dilinde

Bir [Window](window.md) mixin'e gerek duymaz: `local_menu`'su açtığı menüdür. Orada bir `ContextMenu` alt öğesini ya da menü çubuğunun da gösterdiği bir `SubMenu`'yü adlandırın; böylece ikisi tek bir liste olur:

```nml
from navml.commands import CloseWindow, NextWindow, ZoomWindow
from navml.widgets.menu.context_menu import ContextMenu
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.window import Window

#: A window whose right click offers its own commands.
NotesWindow(Window):
    title: "Notes"
    local_menu: notes_menu

    ContextMenu:
        id: notes_menu
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

Bir [InputLine](input-line.md)'ın kendine ait *Kes*, *Kopyala*, *Yapıştır*, *Temizle* ve *Tümünü seç* öğeleri vardır.

## Python'da

Başka her widget `ContextMenuHost`'u karıştırır ve bir `ContextMenu` alt öğesi tutar:

<!-- shot: 46x12 -->
```python
from navml.widgets import ContextMenu, ContextMenuHost, ListViewer, Window
from navml.widgets.dialog.commands import ClipboardCopy, SelectAll


class FileList(ContextMenuHost, ListViewer):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        menu = ContextMenu(parent=self)
        menu.add_item("~C~opy", ClipboardCopy, "Ctrl-Ins")
        menu.add_line()
        menu.add_item("Select ~a~ll", SelectAll)

    def prepare_context(self, x: int, y: int) -> None:
        index = self.index_at(x, y)          # move to the row clicked first
        if index is not None:
            self.cursor = index


def example() -> Window:
    window = Window(title="Files", x=2, y=1, width=36, height=10)
    files = FileList(parent=window, framed=False)
    files.pin_edges(left=1, right=1, top=1, bottom=1)
    files.items = ["notes.txt", "report.pdf", "photo.jpg", "backup.tar"]
    window.first_focus = files
    return window
```

Seçilen komut, o anda klavyeye sahip olan öğeden değil, ev sahibinden çalışır; bu yüzden ona ev sahibinin `on_*` işleyicileri ve `commands:`'ı yanıt verir.

## Kancalar

Bir ev sahibi bunları geçersiz kılabilir; her birinin bir varsayılanı vardır.

| Metot | Varsayılan | Nedir |
|---|---|---|
| `context_menu()` | ilk görünür `ContextMenu` alt öğesi | Şimdi gösterilecek menü, ya da hiçbiri için None. İşaretçinin altındakine bağlı bir menü kurmak için geçersiz kılın. |
| `prepare_context(x, y)` | hiçbir şey | Kutu açılmadan önce ev sahibinin kendi imlecini tıklanan yere taşır. |
| `context_point()` | metin imlecinin altı, yoksa `(1, 1)` | Klavyenin kutuyu açtığı yer. |
| `context_focus` | `True` | Menüyü açmanın klavyeyi ev sahibine verip vermediği. |

Sağ düğmeye başka bir anlam veren bir ev sahibi, bir tıklama için `context_menu()`'den None döndürür.

Başka kod, bir sınıfın her ev sahibine `contribute(HostClass, add)` ile öğe ekler; burada `add(host, menu)` onları ekler. Öğeler kutu kapanınca yeniden çıkarılır ve `withdraw()` katkıyı geri alır.

## Tuşlar

| Tuş | Ne yapar |
|---|---|
| Sağ tıklama | İşaretçinin yerinde hazırlar, sonra menüyü orada açar |
| Menu, Shift+F10 | `ShowContextMenu` komutu: menüyü `context_point()`'te açar |

Kutunun içinde tuşlar bir [PopupMenu](popup-menu.md)'nünkilerdir ve sağ düğme de seçer.

## Ayrıca bakınız

- [`ContextMenu`, kütüphane başvurusunda](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Pencereler ve menüler](../10-windows-and-menus.md)
