# Projeler

![Bir proje: solda klasörünün ağacı, sekmelerde iki dosya ve ikincisinin metni](shots/project.svg)

*Dosya > Projeler > Aç*, bir [ağaçtan](../trees.md#dizin-değiştirme) bir klasör seçer ve onu proje olarak açar: solda
klasörün dosyalarını bir ağaçta, metnin üstünde de her açık dosya için bir sekme gösteren bir düzenleyici penceresi.
Klasör diskte ya da bir panelin ulaştığı herhangi bir yerde, örneğin bir SFTP sunucusunda, bir arşivde ya da bir
kapsayıcıda olabilir; başka bir sürücüdeki dosya, `F4`'ün orada yaptığı gibi getirilir ve kaydettiğinizde yerine
konur.

| Tuş ya da fare | Ne yapar |
|---|---|
| Ağaçta bir dosya üzerinde `Enter` ya da çift tıklama | Onu bir sekmede açar ya da sekmesini öne getirir |
| Bir dizin üzerinde `Enter`, `+`, `-` | Dalı açar ya da kapatır |
| `Alt+F1` | Ağaç ile metin arasında geçiş yapar |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Sonraki sekme, bir önceki |
| Bir sekmeye tıklama | Dosyasını gösterir |
| Bir sekmenin `×` işaretine tıklama | Onu kapatır; metin değiştiyse önce sorar |
| Bir sekmeyi sürükleme | Onu şerit boyunca taşır |
| Bir sekmeye sağ tıklama | *Kapat*, *Tümünü kapat*, *Diğerlerini kapat* |
| Ağaç ile metin arasındaki çizgiyi sürükleme | Ağacı genişletir ya da daraltır; çift tıklama eski hâline getirir |
| Ağaçta `Ctrl+R`, `Ctrl+H` | Ağacı yeniden okur; nokta dosyalarını gösterir ya da gizler |

Her sekme kendi imlecini, bloğunu, işaretçilerini ve geri alma geçmişini tutar; `F2`, arama ve *Editör* menüsü
gösterilen sekme üzerinde çalışır. `Ctrl+F2` değişmiş her sekmeyi kaydeder. Pencereyi kapatmak, değişmiş her dosyayı
sırayla sorar.

*Dosya > Projeler > Liste*, daha önce açılan projeleri en yeniden başlayarak, daha önce düzenlenen dosyalar
listesinin yaptığı gibi listeler (`Space` birini sabitler, `Delete` onu unutur). Bir proje, bıraktığınız gibi yeniden
açılır: sekmeleri, gösterilen sekme, her dosyanın konumu, ağacın genişliği ve açık dalları. Açılan son beş proje,
`1`'den `5`'e kadar numaralanmış olarak *Projeler* menüsünün kendisinin sonunda da listelenir.
