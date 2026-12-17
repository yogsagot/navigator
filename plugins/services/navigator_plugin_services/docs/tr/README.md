# Hizmetler

*Araçlar > Eklentiler > Hizmetler* sistemin hizmetlerini listeler ve onları systemd, OpenRC, runit ya da SysVinit üzerinden
denetler.

![Hizmetler penceresi: durumlarıyla ve açılışta başlayıp başlamadıklarıyla yedi birim](shots/services.svg)

| Tuş | Ne yapar |
|---|---|
| `Enter` | Bir hizmetin ayrıntılarını gösterir |
| `F3` | Günlüğünü gösterir ve izler |
| `F4` | Yapılandırmasını düzenler |
| `F5`, `F6`, `F7` | Başlatır, yeniden başlatır, yeniden yükler |
| `F8`, `Del` | Sorduktan sonra durdurur |
| `Ctrl+E`, `Ctrl+D` | Açılışta başlamayı etkinleştirir ve devre dışı bırakır |
| `Ctrl+U` | Kendi hizmetlerinizi gösterir |
| `Ctrl+A` | Her türden birimi gösterir |
| `Ctrl+S` | Listeyi filtreler |
| `Ctrl+R` | Listeyi yeniden okur |

Bir sistem hizmetini değiştirmek genellikle root gerektirir; bu size önerilir.
