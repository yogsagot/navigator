<!-- source: 2c764be8188a -->
# TabStrip

Her belge için bir sekme, her birinin kendi kapatma işaretiyle bir sekme satırı: bir düzenleyici penceresinin
metninin üstünde gösterdiği şey. Bir [TabView](tab-view.md)'ın aksine hiçbir sayfaya sahip değildir. Başlıkları tutar
ve farenin ne istediğini olaylar olarak söyler; içinde durduğu pencere belgelerini değiştirir, kapatır ve yeniden
sıralar.

![Üç sekmelik bir satırı olan bir pencere, ikincisi kaydedilmemiş olarak işaretli](../../en/widgets/shots/tab-strip.svg)

## İşaretleme dilinde

`items`, Python'dan atanan bir `TabItem` demetidir; işaretleme şeridi yerleştirir ve olaylarını işler.

```nml
from navml.widgets.tab_strip import TabStrip
from navml.widgets.window import Window

#: Several documents, a tab each.
DocumentsWindow(Window):
    title: "Documents"

    TabStrip:
        id: tabs
        x: 1
        y: 1
        height: 1
        anchors:
            right: 1
```

```python
# documents_window.py
from navml.widgets.tab_strip import TabClosing, TabItem, TabMoved, TabSelected
from navml.widgets.window import Window


class DocumentsWindow(Window):
    def show(self, names: list[str]) -> None:
        self.tabs.items = tuple(TabItem(name) for name in names)
        self.tabs.current = 0

    async def on_tabs_tab_selected(self, event: TabSelected) -> bool:
        self.tabs.current = event.index         # the strip only asks; the window decides
        return True

    async def on_tabs_tab_closing(self, event: TabClosing) -> bool:
        items = list(self.tabs.items)
        del items[event.index]
        self.tabs.items = tuple(items)          # a new tuple: a changed one would not count
        self.tabs.current = min(self.tabs.current, len(items) - 1)
        return True

    async def on_tabs_tab_moved(self, event: TabMoved) -> bool:
        items = list(self.tabs.items)
        items.insert(event.new, items.pop(event.old))
        self.tabs.items = tuple(items)
        self.tabs.current = event.new
        return True
```

## Python'da

<!-- shot: 52x7 -->
```python
from navml.widgets.tab_strip import TabItem, TabStrip
from navml.widgets.window import Window


def example() -> Window:
    window = Window(x=1, y=0, width=50, height=6, title="Documents")
    strip = TabStrip(parent=window, x=1, y=1, width=48, height=1)
    strip.items = (
        TabItem("main.py"),
        TabItem("README.md", marked=True, tooltip="Not saved"),
        TabItem("setup.cfg"),
    )
    strip.current = 1
    return window
```

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `items` | `()` | Soldan sağa, `TabItem` olarak sekmeler. Değiştirmek için demeti yenisiyle değiştirin. |
| `current` | `-1` | Geçerli sekmenin indeksi; hiçbiri yoksa `-1`. |
| `first` | `0` | Genişliğine sığmayacak kadar uzun bir satır için görünümdeki ilk sekme. |

Bir `TabItem`; `caption`, `marked` (kaydedilmemiş: adın önünde bir `☼`) ve `tooltip`'tir.

Parçalar: `::tab` (geçerli olanda `:selected`), `::close`, `::mark`, `::arrow`.

| Metot | Ne yapar |
|---|---|
| `reveal(index)` | *index* sekmesi görünür olacak şekilde kaydırır |
| `scroll(delta)` | Satırı *delta* sekme kadar ilerletir |
| `tab_at(x)` | *x* sütununun altındaki sekme |

## Olaylar

| Olay | Ne zaman | İşleyici |
|---|---|---|
| `TabSelected(index)` | Bir sekmeye basılır | `on_tab_selected` |
| `TabClosing(index)` | `×` işaretine tıklanır | `on_tab_closing` |
| `TabMoved(old, new)` | Basılı tutulan bir sekme bir komşusunun yarısını geçecek kadar sürüklenir | `on_tab_moved` |

Sağ tıklama *Kapat*, *Tümünü kapat* ve *Bu hariç tümünü kapat* öğelerinden oluşan bir menü açar; bunlar şeritten
dışarıya doğru `CloseTab`, `CloseAllTabs` ve `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) komutlarını
ister: onları pencere işler. Tekerlek ve oklar, genişliğe sığmayacak kadar uzun bir satırı kaydırır.

## Ayrıca bakınız

- [`TabStrip`, kütüphane başvurusunda](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Olaylar, komutlar ve tuşlar](../05-events-commands-keys.md)
